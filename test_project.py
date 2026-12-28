from project import tokenizer, build_index, load_documents, search_index
import pytest, math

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

def test_search_index_ranking():
    index = {
        "total_docs": 3,
        "doc_lengths": {
            "text1.txt": 4,
            "text2.txt": 2,
            "text3.txt": 3,
        },
        "inverted": {
            "python": {"text1.txt": 1, "text2.txt": 1},
            "search": {"text1.txt": 1},
            "java": {"text3.txt": 2},
        },
    }

    results = search_index("python", index)

    # Both text1 and text2 have 1 occurrence, but text2 is shorter so it ranks higher
    assert [doc for doc, _ in results] == ["text2.txt", "text1.txt"]

    expected_idf = math.log(3 / 2)
    assert results[0][1] == pytest.approx((1 / 2) * expected_idf)
    assert results[1][1] == pytest.approx((1 / 4) * expected_idf)


def test_search_index_multi_word_query():
    index = {
        "total_docs": 3,
        "doc_lengths": {"a.txt": 2, "b.txt": 2, "c.txt": 2},
        "inverted": {
            "python": {"a.txt": 1, "b.txt": 1},
            "search": {"b.txt": 1},
            "rust": {"c.txt": 1},
        },
    }

    results = search_index("python search", index)

    # b.txt matches both words, so it should beat a.txt
    assert results[0][0] == "b.txt"
    assert results[1][0] == "a.txt"
    assert len(results) == 2


def test_search_index_missing_word():
    index = {
        "total_docs": 2,
        "doc_lengths": {"a.txt": 2, "b.txt": 2},
        "inverted": {"python": {"a.txt": 1}},
    }

    assert search_index("nonexistent", index) == []


def test_search_index_empty_or_stopword_query():
    index = {
        "total_docs": 1,
        "doc_lengths": {"a.txt": 2},
        "inverted": {"python": {"a.txt": 1}},
    }

    assert search_index("", index) == []
    assert search_index("the and is", index) == []