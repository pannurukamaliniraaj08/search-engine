import re, math, argparse,sys
from pathlib import Path
from pypdf import PdfReader
from tabulate import tabulate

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
    # returns documents
    return info

# load documents is passed into this function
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
        

def search_index(query, index):
    words = tokenizer(query) #words is list of words from the query
    total_docs = index["total_docs"]
    scores = {}

    for word in words:
        if word in index["inverted"]:
            docs_with_word = len(index["inverted"][word])
            idf = math.log(total_docs / docs_with_word)

            for document, count in index["inverted"][word].items():
                doc_length = index["doc_lengths"][document]
                tf = count / doc_length if doc_length > 0 else 0
                scores[document] = scores.get(document, 0) + (tf * idf)

    return sorted(scores.items(), key=lambda item: item[1], reverse=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--find", nargs="+", default=None, help="Words you want to search")
    args = parser.parse_args()

    if args.find == None:
        sys.exit("Usage: python project.py --find <query>")
    documents = load_documents(".")
    index = build_index(documents)
    for word in args.find:
        results = search_index(word, index)
        print(f"Results for {word}\n",tabulate(results, headers=["Document", "Score"], tablefmt="grid", floatfmt=".4f"))



if __name__ == "__main__":
    main()
        