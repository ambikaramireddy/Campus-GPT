
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
CHROMA_DIR = BASE_DIR / "chroma_db"

COLLEGE_NAME = "CBIT Proddatur"

COLLECTION_NAME = "campusgpt"

EMBED_MODEL = os.getenv(
    "EMBED_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

TOP_K = 5
BROAD_TOP_K = 10

PDF_FILES = [
    "01_about_college.pdf",
    "02_departments.pdf",
    "03_faculty_and_hods.pdf",
    "04_admission_categories_and_fees.pdf",
    "05_placements_and_academics.pdf",
    "06_campus_sports_and_student_life.pdf"
]
