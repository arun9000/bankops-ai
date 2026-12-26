from backend.app.ingestion.pdf_loader import extract_text_from_pdf
from backend.app.ingestion.chunker import create_chunks

# Step 1: Read the PDF
pdf_path = "data/raw/sample_policy.pdf"
pages = extract_text_from_pdf(pdf_path)

# Step 2: Convert extracted text into chunks
chunks = create_chunks(pages, chunk_size=150, overlap=30)

# Step 3: Display the chunks
for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}")
    print(f"Page: {chunk['page']}")
    print(f"Text: {chunk['text']}")