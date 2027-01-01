
# Day 7 - Embeddings & Vector Search

## Project Overview
This project implements semantic search for college FAQs using Sentence Transformers and Qdrant.

It retrieves the top 3 most relevant FAQs based on the meaning of a user's question instead of matching exact keywords.

## Technologies Used
- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- Qdrant Vector Database
- NumPy

## Project Structure
```text
day-7-embeddings-vector-search/
├── data/
│   ├── faqs.json
│   └── test_queries.json
├── embed.py
├── search.py
├── evaluate.py
├── .gitignore
└── README.md
```

## How It Works
1. Load 50 college FAQ questions.
2. Generate embeddings using Sentence Transformers.
3. Store the embeddings in a local Qdrant database.
4. Convert the user's query into an embedding.
5. Calculate similarity and retrieve the top 3 matching FAQs.
6. Evaluate the search using 10 test queries.

## How to Run

Install dependencies:

```bash
pip install sentence-transformers qdrant-client numpy
```

Generate and store embeddings:

```bash
python embed.py
```

Run semantic search:

```bash
python search.py
```

Run evaluation:

```bash
python evaluate.py
```

## Evaluation Results

- Total FAQs: 50
- Test Queries: 10
- Hits: 9
- Misses: 1
- Hit Rate@3: 90.00%

## Hit Rate@3

Hit Rate@3 measures the percentage of test queries for which the expected FAQ appears among the top 3 search results.

Formula:

Hit Rate@3 = (Number of Hits / Total Queries) × 100

= (9 / 10) × 100

= 90%

## Learning Outcomes
- Understanding text embeddings
- Understanding cosine similarity
- Working with vector databases
- Implementing semantic search
- Retrieving top-k results
- Evaluating search performance using Hit Rate@3
