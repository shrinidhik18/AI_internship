
import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi


# --------------------------------------------------
# 1. Load document chunks
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "chunks.json"

with open(DATA_PATH, "r", encoding="utf-8") as file:
    chunks = json.load(file)

if not chunks:
    raise ValueError("No document chunks found in chunks.json")


# --------------------------------------------------
# 2. Tokenize text
# --------------------------------------------------

def tokenize(text):
    """Convert text into lowercase word tokens."""
    return re.findall(r"\b\w+\b", text.lower())


# --------------------------------------------------
# 3. Prepare documents for BM25
# --------------------------------------------------

documents = [
    tokenize(chunk["text"] + " " + chunk["section"])
    for chunk in chunks
]

bm25 = BM25Okapi(documents)


# --------------------------------------------------
# 4. Search function
# --------------------------------------------------

def search(query, top_k=5):
    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    results = []

    for index in ranked_indices[:top_k]:
        chunk = chunks[index]

        results.append({
            "score": float(scores[index]),
            "text": chunk["text"],
            "section": chunk["section"],
            "source": chunk["source"],
            "page": chunk["page"]
        })

    return results


# --------------------------------------------------
# 5. Display search results
# --------------------------------------------------

def display_results(query, top_k=5):
    results = search(query, top_k)

    print(f"\nQuery: {query}")
    print("=" * 70)

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Score: {result['score']:.4f}")
        print(f"Section: {result['section']}")
        print(f"Source: {result['source']}")
        print(f"Page: {result['page']}")
        print(f"Text: {result['text'][:250]}")
        print("-" * 70)


if __name__ == "__main__":
    test_queries = [
        "student library borrowing rules",
        "hostel visitor registration",
        "identity verification for student requests",
        "library membership renewal",
        "hostel maintenance complaints"
    ]

    for query in test_queries:
        display_results(query, top_k=3)
