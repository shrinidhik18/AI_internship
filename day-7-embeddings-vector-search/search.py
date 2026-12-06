
from pathlib import Path

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "qdrant_db"

COLLECTION_NAME = "college_faqs"
MODEL_NAME = "all-MiniLM-L6-v2"

# Load embedding model
model = SentenceTransformer(MODEL_NAME)

# Connect to local Qdrant database
client = QdrantClient(path=str(DB_PATH))

print("\nCollege FAQ Semantic Search")
print("Type 'exit' to quit.\n")

while True:
    query = input("Enter your question: ")

    if query.lower() == "exit":
        break

    # Convert user question into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Search for the top 3 similar FAQs
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding.tolist(),
        limit=3,
        with_payload=True
    ).points

    print("\nTop 3 matching FAQs:")

    for result in results:
        print(f"\nFAQ ID: {result.id}")
        print(f"Similarity Score: {result.score:.4f}")
        print(f"Question: {result.payload['question']}")
        print(f"Answer: {result.payload['answer']}")

    print("\n" + "-" * 50)

client.close()
