# search-engine
my local search engine
# TF-IDF Search Engine
#### Video Demo: <https://youtu.be/wo3GQ9g37p8?si=3KSa8f1nYf3-HleG>
#### Description:

The TF-IDF Search Engine is a modular, command-line tool written in Python that searches across local text, code, and PDF files and ranks the results by relevance using **Term Frequency–Inverse Document Frequency (TF-IDF)** scoring. Unlike a basic "Ctrl+F" search that only checks whether a word appears in a file, this engine evaluates how important each query term is relative to the length of a document and how rare that word is across the entire collection of files.

### What Inspired Me
I wanted to build a practical project that solves a real everyday problem: finding the most relevant file inside a folder full of notes, scripts, and PDFs without relying on heavy external search frameworks. Implementing TF-IDF from scratch using Python's built-in `math` module allowed me to see how real information-retrieval systems weigh common versus rare words.

### Project Files
* **`project.py`** – Contains the full search pipeline and CLI entry point. It defines `tokenizer(s)` (which lowercases text, extracts alphanumeric tokens with `re`, and removes common stopwords), `load_documents(path)` (which recursively scans a directory via `pathlib.Path.rglob` for supported text/code extensions and parses PDFs with `pypdf`), `build_index(documents)` (which builds an inverted index mapping each word to `{document: count}` alongside document lengths), and `search_index(query, index)` (which computes TF-IDF scores via `math.log`, sorts results with `sorted(..., key=lambda item: item[1], reverse=True)`, and returns a ranked list of `(document, score)` tuples). The `main()` function wires everything together with `argparse` and renders results using `tabulate`.
* **`test_project.py`** – Contains unit tests compatible with `pytest` to verify the core functions independently of the CLI. Because `main()` is guarded by `if __name__ == "__main__":`, importing functions from `project.py` during testing does not trigger command-line parsing.
* **`requirements.txt`** – Lists the two third-party packages required to run the project: `pypdf` and `tabulate`. All other modules (`re`, `math`, `argparse`, `sys`, `pathlib`) come from Python's standard library.

### Design Choices & Trade-offs
Several design choices came up during development:
* **CLI Interface (`argparse` vs. `sys.argv`):** I originally considered parsing `sys.argv` directly, which works for simple single-string queries, but switched to `argparse` with `nargs="+"` for `--find` and an optional `--dir` flag. This gives users built-in `--help` documentation and cleanly separates search words from the target directory path.
* **Single Index Build vs. Rebuilding per Word:** When iterating over multi-word queries, loading files and rebuilding the inverted index inside the loop would have slowed the program down significantly. Moving `load_documents()` and `build_index()` outside the loop ensures files are read and indexed only once per run, while keeping the ranking logic fast.
* **Unified vs. Per-Word Output Tables:** I debated whether to print one combined table summing the TF-IDF scores across all query words, or separate ranked tables for each individual word. The `search_index()` function supports cumulative multi-word scoring, and the CLI uses `tabulate` (`tablefmt="grid"`, `floatfmt=".4f"`) so ranked results are easy to scan in the terminal.
* **In-Memory Inverted Index:** Storing `{word: {doc: count}}` in memory keeps the code clean and avoids setting up a database, which is ideal for small-to-medium folders of notes and code. The trade-off is that pointing it at an entire hard drive would consume more memory and run into restricted OS directories.

### Development Workflow
I originally wrote and tested this project locally in **VS Code** to practice a real-world **Git workflow**—creating feature branches, adding a `.gitignore` so virtual environment files (`.venv`) wouldn't be committed, and iterating step by step. Moving the finished code from local VS Code into **cs50.dev** took a bit of extra effort when pasting and syncing files and matching the Codespaces environment, but getting everything running cleanly in both places was a great learning experience.

### Installation & Usage
Install dependencies:
```bash
pip install pypdf tabulate