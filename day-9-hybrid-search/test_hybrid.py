
import json
import numpy as np
from pathlib import Path

from hybrid_search import hybrid_search

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

with open(DATA_DIR / "queries.json", "r", encoding="utf-8-sig") as file:
    queries = json.load(file)

query_embeddings = np.load(DATA_DIR / "query_embeddings.npy")

for query, embedding in zip(queries, query_embeddings):
    results = hybrid_search(query, embedding, top_k=5)

    print(f"\nQuery: {query}")
    print("=" * 70)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"RRF Score: {result['rrf_score']:.6f}")
        print(f"BM25 Rank: {result['bm25_rank']}")
        print(f"Dense Rank: {result['dense_rank']}")
        print(f"Section: {result['section']}")
        print(f"Source: {result['source']}")
        print(f"Text: {result['text'][:200]}")
        print("-" * 70)
