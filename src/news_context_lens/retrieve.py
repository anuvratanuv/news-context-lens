"""Build a newsrag index from the archive and query it."""
from datetime import datetime, timezone

from newsrag import NewsroomRAG, Source

from .archive import all_sources
from .config import RECENCY_HALF_LIFE_DAYS


def build_rag(con) -> NewsroomRAG:
    rag = NewsroomRAG(recency_half_life_days=RECENCY_HALF_LIFE_DAYS)
    for id_, title, text, url, pub in all_sources(con):
        when = (
            datetime.fromisoformat(pub) if pub else datetime.now(timezone.utc)
        )
        rag.add(
            Source(
                id=id_,
                title=title,
                text=text,
                url=url,
                published_at=when,
            )
        )
    return rag
