
from pathlib import Path
from uuid import uuid4
import hashlib
import asyncio

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from backend.app.ingestion.pdf_loader import extract_text_from_pdf
from backend.app.ingestion.chunker import create_chunks

from backend.app.ingestion.embeddings import (
    generate_embedding,
    generate_query_embedding
)

from backend.app.ingestion.storage import (
    save_document,
    save_chunks,
    list_documents,
    get_document_statistics,
    get_document_by_hash,
    delete_document,
)

from backend.app.retrieval.search import search_similar_chunks
from backend.app.agent.answer import generate_answer


# ==================================================
# APPLICATION CONFIGURATION
# ==================================================

app = FastAPI(
    title="BankOps AI",
    description="Intelligent Banking Operations Agent",
    version="0.8.0",
)


class QuestionRequest(BaseModel):
    question: str


# ==================================================
# ROOT ENDPOINT
# ==================================================

@app.get("/")
def root():
    return {
        "message": "Welcome to BankOps AI",
        "status": "running",
    }


# ==================================================
# HEALTH CHECK
# ==================================================

@app.get("/health/live")
def health_check():
    return {"status": "healthy"}


# ==================================================
# EMBEDDING GENERATION WITH RATE LIMITING
# ==================================================

async def generate_embeddings_with_retry(chunks):

    embeddings = []

    for index, chunk in enumerate(chunks):

        # Space requests to reduce Gemini rate-limit errors
        if index > 0:
            await asyncio.sleep(1.0)

        for attempt in range(4):

            try:
                embedding = await asyncio.to_thread(
                    generate_embedding,
                    chunk["text"]
                )

                embeddings.append(embedding)
                break

            except Exception as error:

                error_message = str(error)

                is_rate_limit = (
                    "429" in error_message
                    or "RESOURCE_EXHAUSTED" in error_message
                )

                if is_rate_limit and attempt < 3:

                    wait_time = 20 * (attempt + 1)

                    print(
                        f"Gemini quota reached. "
                        f"Retrying in {wait_time} seconds. "
                        f"Chunk {index + 1}/{len(chunks)}"
                    )

                    await asyncio.sleep(wait_time)

                else:
                    raise

        print(
            f"Embedded chunk {index + 1}/{len(chunks)}"
        )

    return embeddings


# ==================================================
# PDF UPLOAD ENDPOINT
# ==================================================

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_content = await file.read()

    if len(file_content) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF size cannot exceed 20 MB."
        )

    if not file_content.startswith(b"%PDF"):
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is not a valid PDF."
        )

    # Generate SHA-256 fingerprint
    file_hash = hashlib.sha256(file_content).hexdigest()

    # Check for duplicate PDF
    existing_document = get_document_by_hash(file_hash)

    if existing_document:
        return {
            "message": "This PDF has already been uploaded.",
            "duplicate": True,
            "existing_document_id": existing_document["document_id"],
            "filename": existing_document["filename"]
        }

    upload_directory = Path("data/raw")
    upload_directory.mkdir(parents=True, exist_ok=True)

    safe_filename = f"{uuid4().hex}.pdf"
    pdf_path = upload_directory / safe_filename

    try:

        # Save PDF
        pdf_path.write_bytes(file_content)

        # Extract PDF text
        pages = extract_text_from_pdf(str(pdf_path))

        if not any(page["text"].strip() for page in pages):
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this PDF."
            )

        # Create chunks
        chunks = create_chunks(pages)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No text chunks could be created."
            )

        print(f"PDF pages: {len(pages)}")
        print(f"Chunks created: {len(chunks)}")

        # Generate embeddings with retries
        embeddings = await generate_embeddings_with_retry(chunks)

        # Save document
        document_id = save_document(
            file.filename,
            file_hash,
            str(pdf_path)
        )

        # Save chunks and embeddings
        save_chunks(document_id, chunks, embeddings)

        return {
            "message": "PDF uploaded and indexed successfully.",
            "duplicate": False,
            "document_id": document_id,
            "filename": file.filename,
            "pages_processed": len(pages),
            "chunks_created": len(chunks),
        }

    except HTTPException:
        pdf_path.unlink(missing_ok=True)
        raise

    except Exception as error:
        pdf_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )


# ==================================================
# DOCUMENT LIBRARY ENDPOINT
# ==================================================

@app.get("/documents")
def get_documents():

    documents = list_documents()

    return {
        "total_documents": len(documents),
        "documents": documents
    }


# ==================================================
# DELETE DOCUMENT ENDPOINT
# ==================================================

@app.delete("/documents/{document_id}")
def remove_document(document_id: int):

    deleted = delete_document(document_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return {
        "message": "Document, associated chunks, and stored PDF deleted successfully.",
        "document_id": document_id
    }


# ==================================================
# INSIGHTS ENDPOINT
# ==================================================

@app.get("/insights")
def get_insights():
    return get_document_statistics()


# ==================================================
# ASK QUESTION ENDPOINT
# ==================================================

@app.post("/ask")
def ask_question(request: QuestionRequest):

    query_vector = generate_query_embedding(request.question)

    results = search_similar_chunks(
        query_vector,
        limit=3
    )

    answer = generate_answer(
        request.question,
        results
    )

    return {
        "question": request.question,
        "answer": answer,
        "sources": [
            {
                "document_id": item["document_id"],
                "page": item["page"],
            }
            for item in results
        ],
    }
