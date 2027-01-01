
import json
from pathlib import Path

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "qdrant_db"
TEST_FILE = BASE_DIR / "data" / "test_queries.json"

COLLECTION_NAME = "college_faqs"
MODEL_NAME = "all-MiniLM-L6-v2"

# Load test queries
with open(TEST_FILE, "r", encoding="utf-8") as file:
    test_queries = json.load(file)

# Load embedding model
model = SentenceTransformer(MODEL_NAME)

# Connect to Qdrant
client = QdrantClient(path=str(DB_PATH))

hits = 0
total = len(test_queries)

print("\nSemantic Search Evaluation\n")

for test in test_queries:
    query = test["query"]
    expected_id = test["expected_id"]

    # Generate query embedding
    embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Retrieve top 3 results
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding.tolist(),
        limit=3
    ).points

    result_ids = [result.id for result in results]

    # Check whether expected FAQ is in top 3
    if expected_id in result_ids:
        hits += 1
        status = "HIT"
    else:
        status = "MISS"

    print(f"Query: {query}")
    print(f"Expected FAQ ID: {expected_id}")
    print(f"Retrieved IDs: {result_ids}")
    print(f"Result: {status}")
    print("-" * 50)

# Calculate Hit Rate@3
hit_rate = (hits / total) * 100

print("\nEvaluation Summary")
print(f"Total Queries: {total}")
print(f"Hits: {hits}")
print(f"Misses: {total - hits}")
print(f"Hit Rate@3: {hit_rate:.2f}%")

client.close()
