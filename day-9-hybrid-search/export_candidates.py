
import json
from pathlib import Path

import numpy as np
from hybrid_search import hybrid_search

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

with open(DATA_DIR / "queries.json", "r", encoding="utf-8-sig") as file:
    queries = json.load(file)

query_embeddings = np.load(DATA_DIR / "query_embeddings.npy")

all_candidates = []

for query, embedding in zip(queries, query_embeddings):
    results = hybrid_search(query, embedding, top_k=20)

    all_candidates.append({
        "query": query,
        "candidates": results
    })

output_path = DATA_DIR / "hybrid_candidates.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(all_candidates, file, ensure_ascii=False, indent=4)

print("Candidate export complete!")
print("Queries:", len(all_candidates))
print("Candidates per query:", len(all_candidates[0]["candidates"]))
print("Saved to:", output_path)
