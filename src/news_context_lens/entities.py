"""Extract background-relevant queries from an article using OpenRouter."""
import json
from openai import OpenAI
from .config import MAX_ARTICLE_CHARS
from .extract import Article

# Switched to a smarter, free model on OpenRouter for better search queries
OPENROUTER_MODEL = "google/gemma-2-9b-it:free" 

PROMPT = (
    "Extract 3 short search queries to find the HISTORICAL BACKGROUND of this text. "
    "For example, if the text is about a new tax, the query should be 'history of [tax name]'. "
    "Return JSON: {\"queries\": [...]}"
)

def extract_queries(art: Article) -> list[str]:
    # Your API Key is embedded here
    api_key = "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"

    # Connect to OpenRouter
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    try:
        resp = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": art.text[:MAX_ARTICLE_CHARS]},
            ],
        )
        content = resp.choices[0].message.content or "{}"
        return json.loads(content).get("queries", [art.title])
    except Exception as e:
        # If the LLM fails, just use the text as the query
        print(f"LLM Error: {e}")
        return [art.title]
