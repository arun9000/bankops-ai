from backend.app.ingestion.embeddings import generate_query_embedding
from backend.app.retrieval.search import search_similar_chunks
from backend.app.agent.answer import generate_answer


# Step 1: User asks a question
question = "What documents can customers submit to prove their address?"


# Step 2: Convert question into an embedding
query_vector = generate_query_embedding(question)


# Step 3: Retrieve relevant PDF chunks
results = search_similar_chunks(query_vector, limit=3)


# Step 4: Generate an answer using Gemini
answer = generate_answer(question, results)


# Step 5: Display the answer
print("\nBANKOPS AI ANSWER")
print("-------------------------")
print(answer)