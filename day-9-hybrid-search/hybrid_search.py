
from bm25_search import search as bm25_search
from dense_search import search as dense_search

RRF_K = 60

def hybrid_search(query, query_embedding, top_k=5):
    # Retrieve candidates from both search methods
    bm25_results = bm25_search(query, top_k=20)
    dense_results = dense_search(query_embedding, top_k=20)

    combined = {}

    # Add BM25 rankings
    for rank, result in enumerate(bm25_results, start=1):
        key = (
            result["source"],
            result["page"],
            result["section"],
            result["text"]
        )

        if key not in combined:
            combined[key] = {
                **result,
                "rrf_score": 0.0,
                "bm25_rank": None,
                "dense_rank": None
            }

        combined[key]["rrf_score"] += 1 / (RRF_K + rank)
        combined[key]["bm25_rank"] = rank

    # Add dense rankings
    for rank, result in enumerate(dense_results, start=1):
        key = (
            result["source"],
            result["page"],
            result["section"],
            result["text"]
        )

        if key not in combined:
            combined[key] = {
                **result,
                "rrf_score": 0.0,
                "bm25_rank": None,
                "dense_rank": None
            }

        combined[key]["rrf_score"] += 1 / (RRF_K + rank)
        combined[key]["dense_rank"] = rank

    # Sort by combined RRF score
    ranked_results = sorted(
        combined.values(),
        key=lambda item: item["rrf_score"],
        reverse=True
    )

    return ranked_results[:top_k]
