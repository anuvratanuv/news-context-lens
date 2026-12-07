from datetime import datetime

from news_context_lens.archive import all_sources, count, init_db, save
from news_context_lens.extract import Article


def test_save_and_read(tmp_path):
    con = init_db(tmp_path / "t.db")
    art = Article(
        url="https://example.com/1",
        title="T",
        text="body",
        published_at=datetime(2025, 6, 1),
    )
    save(con, art)
    assert count(con) == 1
    rows = all_sources(con)
    assert rows[0][1] == "T"


def test_duplicate_url_ignored(tmp_path):
    con = init_db(tmp_path / "t.db")
    art = Article("https://example.com/1", "T", "b", None)
    save(con, art)
    save(con, art)
    assert count(con) == 1
