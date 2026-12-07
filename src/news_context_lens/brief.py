"""Assemble a cited background brief for a new article."""
from .archive import init_db, save
from .entities import extract_queries
from .extract import extract_article
from .retrieve import build_rag


def make_brief(url: str) -> dict:
    con = init_db()
    art = extract_article(url)
    queries = extract_queries(art)

    # Build the index from PRIOR archive, before saving the new article
    rag = build_rag(con)

    sections = []
    for q in queries:
        try:
            answer = rag.ask(q)
            sections.append({"query": q, "evidence": answer.as_dict()})
        except Exception as exc:  # keep one bad query from killing the brief
            sections.append({"query": q, "error": str(exc)})

    save(con, art)

    return {
        "article": {
            "title": art.title,
            "url": art.url,
            "published_at": str(art.published_at) if art.published_at else None,
        },
        "queries": sections,
    }
