import re
from pathlib import Path

STOPWORDS = {"a", "an", "the", "and", "or", "in", "on", "at", "to", "for", "of", "is", "are", "was", "this", "that"}
def tokenizer(s):
    words = []
    for word in re.findall(r"[a-z0-9]+", s.lower()):
        if word not in STOPWORDS:
            words.append(word)
    return words


ACCFORMATS = {".pdf", ".txt", ".md", ".py", ".rst", ".csv", ".tsv", ".log", ".js", ".ts", ".html", ".css", ".sql", ".sh",
              ".json", ".xml", ".yaml", ".yml", ".toml", ".ini", ".cfg"}
def load_documents(path):
    info = {}
    file = Path(path)
    for item in file.rglob("*"):
        if item.suffix.lower() in ACCFORMATS:
            if item.is_file():
                content = item.read_text(encoding="utf-8")
                info[str(item)] = content
    return info