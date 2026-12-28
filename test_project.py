from project import tokenizer
import pytest

def test_tokenizer():
    assert tokenizer("Hello World") == ["hello", "world"]
    assert tokenizer("Python 3 and CS50P!! in 2026") == ["python", "3", "cs50p", "2026"]

def test_example_temp_files(tmp_path):
    sub = tmp_path / "nested"
    sub.mkdir()

    good_file = sub / "settings.json"
    good_file.write_text('{"theme": "dark"}', encoding="utf-8")

    ignored_file = tmp_path / "notes.log"
    ignored_file.write_text("some log data", encoding="utf-8")

    assert good_file.exists()
    assert ignored_file.is_file()