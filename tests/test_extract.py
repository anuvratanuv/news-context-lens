from datetime import datetime

from news_context_lens.extract import Article


def test_article_dataclass_holds_fields():
    a = Article(
        url="https://example.com/x",
        title="Hello",
        text="Body",
        published_at=datetime(2025, 1, 1),
    )
    assert a.title == "Hello"
    assert a.text == "Body"
