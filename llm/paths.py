from pathlib import Path
from typing import List

# ============================================================================
# Project roots
# ============================================================================

LLM_DIR: Path = Path(__file__).resolve().parent
PROJECT_ROOT: Path = LLM_DIR.parent

AFU_DIR: Path = PROJECT_ROOT / "afu"
RELEASES_DIR: Path = PROJECT_ROOT / "releases"
DECISIONS_DIR: Path = PROJECT_ROOT / "decisions"
WIKI_DIR: Path = PROJECT_ROOT / "wiki"

CONFIG_DIR: Path = LLM_DIR / "config"
INGEST_DIR: Path = LLM_DIR / "ingest"
INDEX_DIR: Path = LLM_DIR / "index"
QUERY_DIR: Path = LLM_DIR / "query"
PROVIDERS_DIR: Path = LLM_DIR / "providers"
UTILS_DIR: Path = LLM_DIR / "utils"
DATA_DIR: Path = LLM_DIR / "data"

# ============================================================================
# Data artifacts
# ============================================================================

CATALOG_PATH: Path = DATA_DIR / "catalog.jsonl"
CHUNKS_PATH: Path = DATA_DIR / "chunks.jsonl"

SQLITE_DB: Path = DATA_DIR / "wiki.db"
FAISS_INDEX_FILE: Path = DATA_DIR / "faiss.index"
FAISS_META_FILE: Path = DATA_DIR / "faiss_meta.json"

ARCHITECTURE_CONFIG_FILE: Path = CONFIG_DIR / "architettura_v1.yaml"

# ============================================================================
# Corpus roots
# ============================================================================

DEFAULT_CORPUS_ROOTS: List[Path] = [
    AFU_DIR,
    RELEASES_DIR,
    DECISIONS_DIR,
]

# ============================================================================
# Utility functions
# ============================================================================

def ensure_data_dirs() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def ensure_project_dirs() -> None:
    for path in [
        AFU_DIR,
        RELEASES_DIR,
        DECISIONS_DIR,
        WIKI_DIR,
        CONFIG_DIR,
        DATA_DIR,
    ]:
        path.mkdir(parents=True, exist_ok=True)


def get_corpus_roots(existing_only: bool = True) -> List[Path]:
    if existing_only:
        return [p for p in DEFAULT_CORPUS_ROOTS if p.exists()]
    return DEFAULT_CORPUS_ROOTS.copy()


def require_exists(path: Path) -> Path:
    if not path.exists():
        raise FileNotFoundError(f"Path not found: {path}")
    return path


def as_posix(path: Path) -> str:
    return path.as_posix()
