"""FastAPI app: the entry point."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse
from typing import Optional
import os

from .archive import count, init_db
from .brief import make_brief

app = FastAPI(title="News Context Lens", version="0.1.0")

@app.get("/")
def read_root():
    html_path = os.path.join(os.path.dirname(__file__), "index.html")
    return FileResponse(html_path)

class BriefRequest(BaseModel):
    url: Optional[str] = None
    text: Optional[str] = None

@app.get("/health")
def health():
    return {"ok": True, "archived_articles": count(init_db())}

@app.post("/brief")
def brief(req: BriefRequest):
    try:
        # Accept either a URL or raw text
        return make_brief(url=req.url, text=req.text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Internal error processing the request.")
