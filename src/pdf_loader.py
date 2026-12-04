"""Read PDFs with PyMuPDF. Normal text and tables are extracted separately.

Each table row becomes one sentence-like Document so the column meaning is kept,
for example: "Civil Engineering | Level: B.Tech | Seats: 30 | Last cut-off rank: 41740".
"""
from pathlib import Path
import pymupdf  # PyMuPDF
from langchain_core.documents import Document
from src.config import DATA_DIR, COLLEGE_NAME, TOPIC_BY_PREFIX

FOOTER_MARGIN = 50  # points from the bottom of the page treated as footer


def _clean(cell) -> str:
    if cell is None:
        return ""
    return " ".join(str(cell).split())


def _topic_for(path: Path) -> str:
    return TOPIC_BY_PREFIX.get(path.name[:2], "general")


def _row_to_text(header, row, topic: str) -> str:
    cells = [_clean(c) for c in row]
    head = [_clean(h) or f"Column {i + 1}" for i, h in enumerate(header)]
    if not any(cells):
        return ""
    cells = [c if c else "not available" for c in cells]
    if len(head) == 2:
        # key / value tables such as Field | Details
        return f"{COLLEGE_NAME} ({topic}) - {cells[0]}: {cells[1]}"
    parts = [f"{head[i]}: {cells[i]}" for i in range(1, min(len(head), len(cells)))]
    return f"{COLLEGE_NAME} ({topic}) - {cells[0]} | " + " | ".join(parts)


def _inside(block_bbox, table_bboxes) -> bool:
    bx0, by0, bx1, by1 = block_bbox
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    return any(x0 <= cx <= x1 and y0 <= cy <= y1 for x0, y0, x1, y1 in table_bboxes)


def load_pdf(path: Path) -> list[Document]:
    docs: list[Document] = []
    topic = _topic_for(path)
    base_meta = {"college": COLLEGE_NAME, "source": path.name, "topic": topic}

    with pymupdf.open(path) as pdf:
        for page_no, page in enumerate(pdf, start=1):
            table_bboxes = []
            for table in page.find_tables().tables:
                rows = table.extract()
                table_bboxes.append(tuple(table.bbox))
                if len(rows) < 2:
                    continue
                header = rows[0]
                for row in rows[1:]:
                    text = _row_to_text(header, row, topic)
                    if text:
                        docs.append(Document(
                            page_content=text,
                            metadata={**base_meta, "page": page_no, "type": "table_row"},
                        ))

            blocks = page.get_text("blocks", sort=True)
            paragraphs = []
            for x0, y0, x1, y1, text, *_ in blocks:
                if y0 > page.rect.height - FOOTER_MARGIN:
                    continue  # page footer
                if _inside((x0, y0, x1, y1), table_bboxes):
                    continue  # already captured as table rows
                text = " ".join(text.split())
                if text:
                    paragraphs.append(text)
            if paragraphs:
                docs.append(Document(
                    page_content="\n\n".join(paragraphs),
                    metadata={**base_meta, "page": page_no, "type": "text"},
                ))
    return docs


def load_all(data_dir: Path = DATA_DIR) -> list[Document]:
    pdfs = sorted(Path(data_dir).glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"No PDF files found in {data_dir}")
    docs: list[Document] = []
    for pdf in pdfs:
        docs.extend(load_pdf(pdf))
    return docs
