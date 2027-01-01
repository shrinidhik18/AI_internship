
import json
import numpy as np

from dense_search import search

BASE_DIR = __import__("pathlib").Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

with open(DATA_DIR / "queries.json", "r", encoding="utf-8-sig") as file:
    queries = json.load(file)

query_embeddings = np.load(DATA_DIR / "query_embeddings.npy")

if len(queries) != len(query_embeddings):
    raise ValueError("Query and embedding counts do not match!")

for query, embedding in zip(queries, query_embeddings):
    results = search(embedding, top_k=3)

    print(f"\nQuery: {query}")
    print("=" * 70)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Score: {result['score']:.4f}")
        print(f"Section: {result['section']}")
        print(f"Source: {result['source']}")
        print(f"Text: {result['text'][:200]}")
        print("-" * 70)
