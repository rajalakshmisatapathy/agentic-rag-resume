from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# ── Paths ──────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DIR  = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# ── LLM ────────────────────────────────────────────────
GROQ_API_KEY   = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
LLM_MODEL      = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")

# ── Embeddings ─────────────────────────────────────────
EMBEDDING_MODEL = "nomic-embed-text"

# ── Chunking ───────────────────────────────────────────
CHUNK_SIZE    = 500
CHUNK_OVERLAP = 50

# ── ChromaDB ───────────────────────────────────────────
CHROMA_DIR        = BASE_DIR / "chroma_db"
CHROMA_COLLECTION = "resumes"

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
