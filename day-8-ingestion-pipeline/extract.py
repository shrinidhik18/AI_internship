
import pdfplumber
from pathlib import Path

PDF_DIR = Path(__file__).parent / "pdfs"

def extract_pdf(pdf_path):
    print("\n" + "=" * 60)
    print("FILE:", pdf_path.name)
    print("=" * 60)

    with pdfplumber.open(pdf_path) as pdf:
        print("TOTAL PAGES:", len(pdf.pages))

        for page_number, page in enumerate(pdf.pages, start=1):
            print(f"\n--- PAGE {page_number} ---")

            # Extract text
            text = page.extract_text()
            print(text if text else "No text found")

            # Extract tables
            tables = page.extract_tables()

            for table_number, table in enumerate(tables, start=1):
                print(f"\nTABLE {table_number}:")
                for row in table:
                    print(row)

if __name__ == "__main__":
    for pdf_file in PDF_DIR.glob("*.pdf"):
        extract_pdf(pdf_file)
