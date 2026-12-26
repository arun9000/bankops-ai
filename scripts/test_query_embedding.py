from backend.app.ingestion.embeddings import generate_query_embedding

question = "What documents are accepted as proof of address?"

vector = generate_query_embedding(question)

print("Query embedding generated successfully!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])