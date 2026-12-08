"""Assemble a cited background brief using live web search."""
import json
from duckduckgo_search import DDGS
from .archive import init_db, save
from .entities import extract_queries
from .extract import extract_article

def make_brief(url: str) -> dict:
    con = init_db()
    art = extract_article(url)
    queries = extract_queries(art)

    sections = []
    
    try:
        with DDGS() as ddgs:
            for q in queries:
                evidence = []
                try:
                    # Get top 2 results to keep it fast
                    results = list(ddgs.text(q, max_results=2))
                    
                    for res in results:
                        res_url = res.get("href")
                        res_title = res.get("title")
                        
                        try:
                            hist_art = extract_article(res_url)
                            save(con, hist_art) 
                            evidence.append({
                                "title": res_title,
                                "url": res_url,
                                "excerpt": hist_art.text[:500] + "..."
                            })
                        except Exception:
                            continue # Skip if the site blocks us
                            
                except Exception as exc:
                    evidence.append({"error": f"Search failed for {q}"})
                    
                sections.append({"query": q, "evidence": evidence})
    except Exception as e:
        # If the search engine blocks us entirely, don't crash the app
        sections.append({"error": "Search engine is currently blocking requests. Try again later."})

    save(con, art)

    return {
        "article": {
            "title": art.title,
            "url": art.url,
            "published_at": str(art.published_at) if art.published_at else None,
        },
        "context": sections,
    }
