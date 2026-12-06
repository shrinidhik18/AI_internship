
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

# Load test questions
with open(BASE_DIR / "test_queries.json", encoding="utf-8") as file:
    queries = json.load(file)


def evaluate_chunks(chunk_file):
    with open(BASE_DIR / chunk_file, encoding="utf-8") as file:
        chunks = json.load(file)

    results = []

    for query in queries:
        keyword = query["expected_keyword"].lower()

        # Find chunks containing the expected answer
        matching_chunks = [
            chunk for chunk in chunks
            if keyword in chunk["text"].lower()
        ]

        results.append({
            "question": query["question"],
            "found": len(matching_chunks) > 0,
            "matching_chunks": len(matching_chunks)
        })

    hits = sum(result["found"] for result in results)
    hit_rate = (hits / len(queries)) * 100

    return results, hit_rate


if __name__ == "__main__":
    fixed_results, fixed_rate = evaluate_chunks("chunks_fixed.json")
    heading_results, heading_rate = evaluate_chunks("chunks_heading.json")

    print("\nCHUNKING STRATEGY COMPARISON")
    print("-" * 55)

    print(f"Fixed-size Hit Rate: {fixed_rate:.2f}%")
    print(f"Heading-based Hit Rate: {heading_rate:.2f}%")

    print("\nQUESTION-WISE RESULTS")
    print("-" * 55)

    for i, query in enumerate(queries):
        print(f"\nQ{i + 1}: {query['question']}")
        print("Fixed-size:", "Found" if fixed_results[i]["found"] else "Not Found")
        print("Heading-based:", "Found" if heading_results[i]["found"] else "Not Found")
