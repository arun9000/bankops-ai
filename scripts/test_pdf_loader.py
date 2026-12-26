from backend.app.ingestion.pdf_loader import extract_text_from_pdf

pdf_path = "data/raw/sample_policy.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:
    print(f"\nPage Number: {page['page']}")
    print(page["text"])