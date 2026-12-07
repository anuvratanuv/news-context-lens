"""Fetch a URL and extract title, text, publish date."""
import json
from dataclasses import dataclass
from datetime import datetime

import trafilatura


@dataclass
class Article:
    url: str
    title: str
    text: str
    published_at: datetime | None


def extract_article(url: str) -> Article:
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        raise ValueError(f"Could not fetch {url}")
        
    # We removed 'include_metadata=True' because the library updated
    raw = trafilatura.extract(
        downloaded,
        output_format="json",
        with_metadata=True,
    )
    
    if not raw:
        raise ValueError(f"Could not extract readable text from {url}")
    data = json.loads(raw)
    published = data.get("date")
    
    # Safely checks if the date exists and is long enough before using it
    parsed_date = None
    if published and len(str(published)) >= 10:
        try:
            parsed_date = datetime.fromisoformat(published)
        except ValueError:
            pass
            
    return Article(
        url=url,
        title=data.get("title") or url,
        text=data.get("text") or "",
        published_at=parsed_date,
    )
