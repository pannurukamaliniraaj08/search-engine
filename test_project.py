from project import tokenizer
import pytest

def test_tokenizer():
    assert tokenizer("Hello World") == ["hello", "world"]
    assert tokenizer("Python 3 and CS50P!! in 2026") == ["python", "3", "cs50p", "2026"]