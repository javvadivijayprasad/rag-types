"""Hybrid search RAG: a word search and a meaning search, joined by rank.
A teaching demo, not production code. Plain Python, nothing to install."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
chunks = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
tests = [line.split(" | ") for line in (HERE / "questions.txt").read_text(encoding="utf-8").strip().split("\n")]
vectors = json.loads((HERE / "vectors.json").read_text(encoding="utf-8"))  # made by make_vectors.py

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def word_scores(question):
    # search 1: count the words the question shares with each chunk
    return [len(words(question) & words(c)) for c in chunks]

def meaning_scores(question):
    # search 2: how close the question's vector is to each chunk's vector (cosine)
    q = vectors[question]
    def cosine(a, b):
        dot = sum(x * y for x, y in zip(a, b))
        return dot / (sum(x * x for x in a) ** 0.5 * sum(y * y for y in b) ** 0.5)
    return [cosine(q, vectors[c]) for c in chunks]

def ranks(scores):
    # 1 is best. Equal scores share the same rank.
    return [1 + sum(1 for other in scores if other > s) for s in scores]

def hybrid_scores(question):
    # reciprocal rank fusion: each search gives a chunk 1 / (60 + its rank). Add the two.
    by_words, by_meaning = ranks(word_scores(question)), ranks(meaning_scores(question))
    return [1 / (60 + a) + 1 / (60 + b) for a, b in zip(by_words, by_meaning)]

names = [c.split(":")[0] for c in chunks]
searches = [("words", word_scores), ("meaning", meaning_scores), ("hybrid", hybrid_scores)]
right = {name: 0 for name, _ in searches}

for question, want in tests:
    print("Q:", question, "| answer is in:", want)
    for name, search in searches:
        scores = search(question)
        got = names[scores.index(max(scores))]
        right[name] += got == want
        order = [names[i] for i in sorted(range(len(chunks)), key=lambda i: -scores[i])][:3]
        print("   %-8s picked %-11s %-5s top 3: %s" % (name, got, "RIGHT" if got == want else "WRONG", ", ".join(order)))
print()
for name, _ in searches:
    print("%-8s right chunk for %d of %d questions" % (name, right[name], len(tests)))
