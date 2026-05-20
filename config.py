"""
CodeLens – centralised configuration.
All paths, model names, and settings live here.
"""
import os
from pathlib import Path

ROOT = Path(__file__).parent

# ── Paths ──────────────────────────────────────────────────────────────────
DB_PATH   = os.getenv("CODELENS_DB_PATH",   str(ROOT / "chroma_db"))
REPO_PATH = os.getenv("CODELENS_REPO_PATH", ".")

# ── Models ─────────────────────────────────────────────────────────────────
EMBED_MODEL = "nomic-ai/nomic-embed-text-v1.5"
LLM_MODEL   = "llama-3.3-70b-versatile"

# ── Ingestion ──────────────────────────────────────────────────────────────
BATCH_SIZE  = 50
CHUNK_SIZE  = 4000
CHUNK_OVERLAP = 400

FILE_TYPES = {
    ".py":   "python",
    ".js":   "js",
    ".ts":   "ts",
    ".html": "html",
    ".md":   "markdown",
    ".css":  None,
    ".json": None,
    ".yaml": None,
    ".yml":  None,
    ".txt":  None,
}

# ── API ────────────────────────────────────────────────────────────────────
API_ALLOWED_ORIGINS = os.getenv(
    "CODELENS_ALLOWED_ORIGINS",
    "http://localhost:3000,http://localhost:8000"
).split(",")
