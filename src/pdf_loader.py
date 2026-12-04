from pathlib import Path
import fitz

from langchain_core.documents import Document

from src.config import DATA_DIR, PDF_FILES, COLLEGE_NAME


def load_pdf(file_path):

    documents = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text("text").strip()

        if text:

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": Path(file_path).name,
                        "page": page_number,
                        "college": COLLEGE_NAME,
                        "type": "text"
                    }
                )
            )

    pdf.close()

    return documents


def load_all_pdfs():

    all_documents = []

    for filename in PDF_FILES:

        file_path = DATA_DIR / filename

        if not file_path.exists():
            print(f"Missing PDF: {filename}")
            continue

        print(f"Loading: {filename}")

        documents = load_pdf(file_path)

        all_documents.extend(documents)

    if not all_documents:
        raise ValueError(
            "No PDF documents found. Check the data folder."
        )

    return all_documents
