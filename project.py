import re

STOPWORDS = {"a", "an", "the", "and", "or", "in", "on", "at", "to", "for", "of", "is", "are", "was", "this", "that"}
def tokenizer(s):
    words = []
    for word in re.findall(r"[a-z0-9]+", s.lower()):
        if word not in STOPWORDS:
            words.append(word)
    return words

