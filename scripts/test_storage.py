from backend.app.ingestion.storage import save_document

document_id = save_document("sample_policy.pdf")

print("Document saved successfully!")
print("Document ID:", document_id)