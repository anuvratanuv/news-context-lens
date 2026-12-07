"""Personal source library backed by SQLite."""
import sqlite3
from datetime import datetime

from .config import ARCHIVE_PATH
from .extract import Article

SCHEMA = """
CREATE TABLE IF NOT EXISTS articles (
    id TEXT PRIMARY KEY,
    url TEXT UNIQUE,
    title TEXT,
    text TEXT,
    published_at TEXT
);
"""


def init_db(path: str | None = None) -> sqlite3.Connection:
    con = sqlite3.connect(str(path or ARCHIVE_PATH))
    con.executescript(SCHEMA)
    return con


def save(con: sqlite3.Connection, art: Article) -> None:
    con.execute(
        "INSERT OR IGNORE INTO articles VALUES (?,?,?,?,?)",
        (
            art.url,
            art.url,
            art.title,
            art.text,
            art.published_at.isoformat() if art.published_at else None,
        ),
    )
    con.commit()


def all_sources(con: sqlite3.Connection) -> list[tuple]:
    return con.execute(
        "SELECT id, title, text, url, published_at FROM articles"
    ).fetchall()


def count(con: sqlite3.Connection) -> int:
    return con.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
