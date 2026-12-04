"""Central settings for CampusGPT. Override any value with an environment variable."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CHROMA_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "campusgpt"

COLLEGE_NAME = "CBIT Proddatur"

EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
TOP_K = int(os.getenv("TOP_K", "5"))

# Maps the leading number of each PDF name to a topic tag stored in chunk metadata.
TOPIC_BY_PREFIX = {
    "01": "about",
    "02": "departments",
    "03": "faculty",
    "04": "admissions_and_fees",
    "05": "placements_and_academics",
    "06": "campus_sports_and_student_life",
}
