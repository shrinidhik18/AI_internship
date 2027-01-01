
import pdfplumber
from pathlib import Path
import json
import re

PDF_DIR = Path(__file__).parent / "pdfs"
OUTPUT_FILE = Path(__file__).parent / "chunks_heading.json"


def heading_based_chunk(text, source, page_number):
    chunks = []
    current_heading = "Introduction"
    current_text = []

    for line in text.split("\n"):
        line = line.strip()

        if not line:
            continue

        # Detect numbered headings such as 1. Introduction or 2.1 Access Rules
        if re.match(r"^\d+(\.\d+)*\.?\s+[A-Z]", line):
            if current_text:
                chunks.append({
                    "text": "\n".join(current_text),
                    "source": source,
                    "page": page_number,
                    "section": current_heading
                })

            current_heading = line
            current_text = []
        else:
            current_text.append(line)

    if current_text:
        chunks.append({
            "text": "\n".join(current_text),
            "source": source,
            "page": page_number,
            "section": current_heading
        })

    return chunks


if __name__ == "__main__":
    all_chunks = []

    for pdf_file in PDF_DIR.glob("*.pdf"):
        with pdfplumber.open(pdf_file) as pdf:
            for page_number, page in enumerate(pdf.pages, start=1):
                text = page.extract_text() or ""

                page_chunks = heading_based_chunk(
                    text, pdf_file.name, page_number
                )

                all_chunks.extend(page_chunks)

    OUTPUT_FILE.write_text(
        json.dumps(all_chunks, indent=4),
        encoding="utf-8"
    )

    print("Heading-based chunking completed!")
    print("Total PDFs:", len(list(PDF_DIR.glob("*.pdf"))))
    print("Total chunks:", len(all_chunks))
    print("Saved to:", OUTPUT_FILE)
