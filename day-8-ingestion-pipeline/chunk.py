
import pdfplumber
from pathlib import Path
import json

PDF_DIR = Path(__file__).parent / "pdfs"
OUTPUT_FILE = Path(__file__).parent / "chunks_fixed.json"

def fixed_size_chunk(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


all_chunks = []

for pdf_file in PDF_DIR.glob("*.pdf"):
    with pdfplumber.open(pdf_file) as pdf:

        for page_number, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""

            for index, chunk in enumerate(fixed_size_chunk(text)):
                all_chunks.append({
                    "text": chunk,
                    "source": pdf_file.name,
                    "page": page_number,
                    "chunk_id": index
                })

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, indent=4, ensure_ascii=False)

print("Fixed-size chunking completed!")
print("Total PDFs:", len(list(PDF_DIR.glob("*.pdf"))))
print("Total chunks:", len(all_chunks))
print("Saved to:", OUTPUT_FILE)
