# News Context Lens

Paste a news article URL → get the **background context** with **citations** from articles you've read before.

Built for people who read news regularly but lose the thread — "what was the context of this again?"

> **Honest note**: This tool does not magically know the news. It builds context from **your own personal archive** of articles. The more you feed it, the better the briefs become.

---

## What it does

1. You paste a news URL.
2. It scrapes the title, full text, and publish date.
3. It extracts 2–3 key entities/claims using an LLM.
4. It searches **your saved past articles** for relevant background.
5. It returns a brief with **inline citations** (title + URL + exact excerpt) — no AI-made-up history.
6. It saves the new article to your archive so context grows over time.

---

## Status

🚧 Early MVP — under active development.

- [x] Project scaffold
- [ ] Article extraction (trafilatura)
- [ ] Personal archive (SQLite)
- [ ] Cited retrieval (newsrag)
- [ ] Entity extraction (LLM)
- [ ] Brief endpoint (FastAPI)
- [ ] Simple web UI
- [ ] Docker + CI

---

## Tech stack

- Python 3.11+
- FastAPI + Uvicorn (API)
- trafilatura (article extraction)
- newsrag (cited retrieval)
- SQLite (personal archive)
- OpenAI-compatible LLM (entity extraction)
- Docker + GitHub Actions (later)

---

## Planned repo structure
