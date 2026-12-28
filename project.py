import re
from pathlib import Path
from pypdf import PdfReader

STOPWORDS = {"a", "an", "the", "and", "or", "in", "on", "at", "to", "for", "of", "is", "are", "was", "this", "that"}
def tokenizer(s):
    words = []
    for word in re.findall(r"[a-z0-9]+", s.lower()):
        if word not in STOPWORDS:
            words.append(word)
    return words


ACCFORMATS = {".txt", ".md", ".py", ".rst", ".csv", ".tsv", ".log", ".js", ".ts", ".html", ".css", ".sql", ".sh",
              ".json", ".xml", ".yaml", ".yml", ".toml", ".ini", ".cfg"}
def load_documents(path):
    info = {}
    file = Path(path)
    for item in file.rglob("*"):
        if item.suffix.lower() in ACCFORMATS:
            if item.is_file():
                content = item.read_text(encoding="utf-8", errors="replace")
                info[str(item)] = content
        elif item.suffix.lower() == ".pdf":
            reader = PdfReader(item)
            pages_text = []
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    pages_text.append(text)

            full_text = "\n".join(pages_text)
            info[str(item)] = full_text
    # returns a document
    return info

def build_index(documents):
    index = {
                "total_docs" : 0,
                "doc_lengths": {},
                "inverted" : {}
             }
    count = 0
    for document in documents:
        words = tokenizer(documents[document])
        length = len(words)
        for word in words:
            # building the inverted part of index
            if word not in index["inverted"]:
                index["inverted"][word] = {}
            index["inverted"][word][document] = index["inverted"][word].get(document, 0) + 1

        if document not in index["doc_lengths"]:
            index["doc_lengths"][document] = length
            count += 1
    index["total_docs"] += count
    return index
        
                

        