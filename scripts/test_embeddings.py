from backend.app.ingestion.embeddings import generate_embedding

sample_text = "Electricity bills are accepted as proof of address."

vector = generate_embedding(sample_text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])
