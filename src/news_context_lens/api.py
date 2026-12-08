"""FastAPI app: the entry point."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse
import os

from .archive import count, init_db
from .brief import make_brief

app = FastAPI(title="News Context Lens", version="0.1.0")

# This serves the HTML page when you open the main URL
@app.get("/")
def read_root():
    html_path = os.path.join(os.path.dirname(__file__), "index.html")
    return FileResponse(html_path)

class BriefRequest(BaseModel):
    url: str

@app.get("/health")
def health():
    return {"ok": True, "archived_articles": count(init_db())}

@app.post("/brief")
def brief(req: BriefRequest):
    try:
        return make_brief(req.url)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Internal error processing the article.")
