"""Extract background-relevant queries from an article using an LLM."""
import json
import os

from openai import OpenAI

from .config import LLM_MODEL, MAX_ARTICLE_CHARS
from .extract import Article

PROMPT = (
    "Extract 3 short search queries that would surface the most relevant "
    "BACKGROUND context for this news article. Focus on named entities, "
    "policies, and prior events. Return JSON: {\"queries\": [...]}"
)


def extract_queries(art: Article) -> list[str]:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        # Fallback: no LLM available — use the title as the only query.
        return [art.title]

    client = OpenAI(api_key=api_key)
    resp = client.chat.completions.create(
        model=LLM_MODEL,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": art.text[:MAX_ARTICLE_CHARS]},
        ],
    )
    content = resp.choices[0].message.content or "{}"
    return json.loads(content).get("queries", [art.title])
