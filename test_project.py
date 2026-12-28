from project import tokenizer, build_index, load_documents
import pytest

def test_tokenizer():
    assert tokenizer("Hello World") == ["hello", "world"]
    assert tokenizer("Python 3 and CS50P!! in 2026") == ["python", "3", "cs50p", "2026"]

def test_load_documents(tmp_path):
    sub = tmp_path / "nested"
    sub.mkdir()
    json_file = sub / "settings.json"
    log_file = tmp_path / "notes.log"

    json_file.write_text('{"theme": "dark"}', encoding="utf-8")
    log_file.write_text("some log data", encoding="utf-8")

    docs = load_documents(tmp_path)

    assert len(docs) == 2
    assert "dark" in docs[str(json_file)]
    assert "some log data" in docs[str(log_file)]

def test_build_index_basic():
    docs = {
        "text1.txt": "Python search engine",
        "text2.txt": "Python is fast and Python is fun",
    }

    index = build_index(docs)

    assert index["total_docs"] == 2
    assert index["doc_lengths"] == {
        "text1.txt": 3,
        "text2.txt": 4,  # "is" and "and" are stopwords
    }
    assert index["inverted"] == {
        "python": {"text1.txt": 1, "text2.txt": 2},
        "search": {"text1.txt": 1},
        "engine": {"text1.txt": 1},
        "fast": {"text2.txt": 1},
        "fun": {"text2.txt": 1},
    }


def test_build_index_empty_documents():
    assert build_index({}) == {
        "total_docs": 0,
        "doc_lengths": {},
        "inverted": {},
    }


def test_build_index_document_with_only_stopwords():
    docs = {"empty.txt": "the and is of"}
    index = build_index(docs)

    assert index["total_docs"] == 1
    assert index["doc_lengths"] == {"empty.txt": 0}
    assert index["inverted"] == {}