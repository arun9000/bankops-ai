from backend.app.ingestion.embeddings import generate_query_embedding
from backend.app.retrieval.search import search_similar_chunks


# Step 1: Ask a question
question = "What documents can customers submit to prove their address?"

# Step 2: Convert question into an embedding
query_vector = generate_query_embedding(question)

# Step 3: Search PostgreSQL
results = search_similar_chunks(query_vector, limit=3)

# Step 4: Display results
print("\nSemantic Search Results:")

for index, result in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Document ID:", result["document_id"])
    print("Page:", result["page"])
    print("Distance:", round(result["distance"], 4))
    print("Content:", result["content"])