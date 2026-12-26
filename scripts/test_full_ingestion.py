from backend.app.ingestion.pdf_loader import extract_text_from_pdf
from backend.app.ingestion.chunker import create_chunks
from backend.app.ingestion.embeddings import generate_embedding
from backend.app.ingestion.storage import save_document, save_chunks


# Step 1: Extract PDF text
pdf_path = "data/raw/sample_policy.pdf"

pages = extract_text_from_pdf(pdf_path)

print("PDF extracted successfully!")


# Step 2: Create text chunks
chunks = create_chunks(
    pages,
    chunk_size=300,
    overlap=50
)

print("Total chunks:", len(chunks))


# Step 3: Generate embeddings
embeddings = []

for chunk in chunks:
    vector = generate_embedding(chunk["text"])
    embeddings.append(vector)

print("Embeddings generated:", len(embeddings))


# Step 4: Save document information
document_id = save_document("sample_policy.pdf")

print("Document ID:", document_id)


# Step 5: Save chunks and embeddings
save_chunks(document_id, chunks, embeddings)

print("All chunks and embeddings saved successfully!")