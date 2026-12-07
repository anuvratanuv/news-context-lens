"""Central configuration. Reads from environment variables."""
import os
from pathlib import Path

ARCHIVE_PATH = Path(os.getenv("NCL_ARCHIVE", "archive.db"))
LLM_MODEL = os.getenv("NCL_LLM_MODEL", "gpt-4o-mini")
RECENCY_HALF_LIFE_DAYS = int(os.getenv("NCL_HALF_LIFE", "120"))
MAX_ARTICLE_CHARS = 8000
