# Day 8 – PDF Ingestion Pipeline

## 1. Objective
To extract text and tables from three PDF manuals and compare fixed-size chunking with heading-based chunking.

## 2. PDF Processing
- Processed 3 PDF manuals.
- Extracted text and tables using pdfplumber.
- Preserved source filename and page number as metadata.

## 3. Chunking Strategies

### Strategy A: Fixed-size chunking
- Chunk size: 500 characters
- Overlap: 100 characters
- Total chunks: 12

### Strategy B: Heading-based chunking
- Split content using numbered section headings.
- Preserved section names.
- Total chunks: 16

## 4. Evaluation Results

| Metric | Fixed-size | Heading-based |
|---|---:|---:|
| Total chunks | 12 | 16 |
| Questions tested | 10 | 10 |
| Questions found | 10 | 10 |
| Hit Rate | 100% | 100% |

## 5. Conclusion
Both chunking strategies achieved a 100% keyword-based hit rate on the 10 test questions.

Fixed-size chunking generated fewer chunks, while heading-based chunking generated more structured chunks with section metadata.

Heading-based chunking can help preserve the context of related information. Further semantic retrieval testing is needed to compare their actual retrieval quality.

## 6. Tools Used
- Python
- pdfplumber
- JSON
- Regular Expressions