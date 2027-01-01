import json
from pathlib import Path

import numpy as np

from bm25_search import search as bm25_search
from dense_search import search as dense_search
from hybrid_search import hybrid_search


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Load test queries
with open(DATA_DIR / "queries.json", "r", encoding="utf-8-sig") as file:
    queries = json.load(file)

# Load precomputed query embeddings
query_embeddings = np.load(DATA_DIR / "query_embeddings.npy")

# Load cross-encoder reranking results
with open(DATA_DIR / "reranked_results.json", "r", encoding="utf-8") as file:
    reranked_data = json.load(file)


# Expected relevant policy section for each query
ground_truth = {
    "identity verification for student requests": "2. Identity Verification",
    "student identity verification எப்படி செய்வது?": "2. Identity Verification",
    "library membership renewal": "3. Renewal and Reservation",
    "நூலக உறுப்பினர் பதிவை எவ்வாறு புதுப்பிப்பது?": "3. Renewal and Reservation",
    "hostel visitor registration": "4. Visitors and Access",
    "விடுதிக்கு வரும் பார்வையாளர்கள் எவ்வாறு பதிவு செய்ய வேண்டும்?": "4. Visitors and Access",
    "hostel maintenance complaints": "2. Maintenance Requests",
    "விடுதியில் பராமரிப்பு பிரச்சினைகளை எவ்வாறு தெரிவிப்பது?": "2. Maintenance Requests",
    "library borrowing limits and loan periods": "2. Borrowing Limits",
    "நூலகத்தில் புத்தகங்களை எத்தனை நாட்களுக்கு கடன் பெறலாம்?": "2. Borrowing Limits",
}


def is_hit(results, expected_section):
    return any(
        result["section"] == expected_section
        for result in results
    )


methods = {
    "BM25": [],
    "Dense": [],
    "Hybrid": [],
    "Hybrid + Reranker": [],
}

print("\nDAY 9 RETRIEVAL EVALUATION")
print("=" * 75)

for index, query in enumerate(queries):

    expected = ground_truth[query]
    embedding = query_embeddings[index]

    bm25_results = bm25_search(query, top_k=5)
    dense_results = dense_search(embedding, top_k=5)
    hybrid_results = hybrid_search(query, embedding, top_k=5)
    reranked_results = reranked_data[index]["results"]

    methods["BM25"].append(is_hit(bm25_results, expected))
    methods["Dense"].append(is_hit(dense_results, expected))
    methods["Hybrid"].append(is_hit(hybrid_results, expected))
    methods["Hybrid + Reranker"].append(
        is_hit(reranked_results, expected)
    )

    print(f"\nQuery {index + 1}: {query}")
    print(f"Expected section: {expected}")

    print("BM25:", "HIT" if methods["BM25"][-1] else "MISS")
    print("Dense:", "HIT" if methods["Dense"][-1] else "MISS")
    print("Hybrid:", "HIT" if methods["Hybrid"][-1] else "MISS")
    print(
        "Hybrid + Reranker:",
        "HIT" if methods["Hybrid + Reranker"][-1] else "MISS"
    )


# Calculate Hit@5
print("\n" + "=" * 75)
print("FINAL HIT@5 COMPARISON")
print("=" * 75)

for method, results in methods.items():
    hits = sum(results)
    total = len(results)
    percentage = (hits / total) * 100

    print(f"{method:22} : {hits}/{total} = {percentage:.2f}%")


# Save evaluation data
evaluation = {
    method: {
        "hits": sum(results),
        "total": len(results),
        "hit_rate": round(sum(results) / len(results) * 100, 2)
    }
    for method, results in methods.items()
}

with open(DATA_DIR / "evaluation_results.json", "w", encoding="utf-8") as file:
    json.dump(evaluation, file, indent=4)

print("\nEvaluation saved to data/evaluation_results.json")