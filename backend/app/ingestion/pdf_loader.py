import pymupdf


def extract_text_from_pdf(pdf_path):
    pages_text = []

    with pymupdf.open(pdf_path) as document:
        for page in document:
            text = page.get_text()

            pages_text.append({
                "page": page.number + 1,
                "text": text
            })

    return pages_text