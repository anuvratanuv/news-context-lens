"""Assemble a cited background brief using live web search."""
import json
from duckduckgo_search import DDGS
from .archive import init_db, save
from .entities import extract_queries
from .extract import extract_article, Article

def make_brief(url: str = None, text: str = None) -> dict:
    con = init_db()
    
    # 1. Get the article data (either from URL or raw text)
    if url:
        art = extract_article(url)
    elif text:
        # If it's raw text, create an Article object manually
        art = Article(
            url="pasted_text",
            title=text[:50] + "..." if len(text) > 50 else text,
            text=text,
            published_at=None
        )
    else:
        raise ValueError("Must provide either a URL or text.")

    # 2. Generate smart search queries using OpenRouter
    queries = extract_queries(art)

    sections = []
    
    # 3. Search the web for context
    try:
        with DDGS() as ddgs:
            for q in queries:
                evidence = []
                try:
                    results = list(ddgs.text(q, max_results=3))
                    
                    for res in results:
                        res_url = res.get("href")
                        res_title = res.get("title")
                        res_body = res.get("body")
                        
                        if res_body:
                            evidence.append({
                                "title": res_title,
                                "url": res_url,
                                "excerpt": res_body
                            })
                        else:
                            try:
                                hist_art = extract_article(res_url)
                                save(con, hist_art) 
                                evidence.append({
                                    "title": res_title,
                                    "url": res_url,
                                    "excerpt": hist_art.text[:500] + "..."
                                })
                            except Exception:
                                pass
                                
                except Exception as exc:
                    evidence.append({"error": f"Search failed for {q}"})
                    
                sections.append({"query": q, "evidence": evidence})
    except Exception as e:
        sections.append({"error": "Search engine is currently blocking requests."})

    # Save to archive if it was a URL
    if url and art.url != "pasted_text":
        save(con, art)

    return {
        "article": {
            "title": art.title,
            "url": art.url,
            "published_at": str(art.published_at) if art.published_at else None,
        },
        "context": sections,
    }
