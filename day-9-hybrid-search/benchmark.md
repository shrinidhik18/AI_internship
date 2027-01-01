\# Day 9: Hybrid Search and Cross-Encoder Reranking



\## 1. Objective



Improve document retrieval by combining keyword-based BM25 search and multilingual dense semantic search using Reciprocal Rank Fusion (RRF). Apply a multilingual cross-encoder to rerank the retrieved candidates.



\## 2. Dataset



\- Total document chunks: 16

\- Source documents: 3 policy manuals

\- Evaluation queries: 10

\- Languages: English and Tamil

\- Evaluation metric: Hit@5



\## 3. Models and Configuration



| Component | Configuration |

|---|---|

| Dense embedding model | paraphrase-multilingual-MiniLM-L12-v2 |

| Embedding dimensions | 384 |

| Sparse retrieval | BM25 (rank-bm25) |

| Hybrid fusion | Reciprocal Rank Fusion |

| RRF constant (k) | 60 |

| Cross-encoder | BAAI/bge-reranker-v2-m3 |

| Reranking candidates | Top 20 |

| Final reranked results | Top 5 |



\## 4. Evaluation Results



Hit@5 measures whether the expected relevant document section appears among the top five retrieved results.



| Retrieval Method | Hits | Hit@5 |

|---|---:|---:|

| BM25 | 6/10 | 60% |

| Dense Retrieval | 9/10 | 90% |

| Hybrid (RRF) | 7/10 | 70% |

| Hybrid + Cross-Encoder | 10/10 | 100% |



\## 5. Observations



\- BM25 performed well on English keyword-based queries but struggled with several Tamil queries.

\- Dense retrieval achieved 90% Hit@5 and handled multilingual queries better.

\- Hybrid RRF achieved 70% Hit@5. Combining sparse and dense rankings did not outperform dense retrieval in this experiment.

\- Cross-encoder reranking improved the hybrid retrieval results to 100% Hit@5.

\- The reranker successfully placed the expected relevant section within the top five results for all 10 evaluation queries.



\## 6. Conclusion



The experiment demonstrates that multilingual dense retrieval combined with cross-encoder reranking can improve retrieval quality across English and Tamil queries.



The Hybrid + Cross-Encoder approach achieved the highest Hit@5 score of 100% (10/10) on the evaluation dataset.



Further testing with a larger dataset and more diverse queries is necessary to determine whether these improvements generalize to other documents and languages.



\## 7. Limitations



\- The evaluation dataset contains only 16 document chunks and 10 queries.

\- The expected relevant sections were manually defined.

\- The reported 100% Hit@5 applies only to this evaluation set and does not guarantee perfect retrieval on unseen queries.

\- Embedding generation and cross-encoder reranking were performed in Google Colab because of local Windows environment restrictions.

