"""Query rewriting RAG: rewrite the question, search with every wording, add up the scores.
A teaching demo, not production code."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
chunks = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
blind = json.loads((HERE / "rewrites_blind.json").read_text(encoding="utf-8"))
titled = json.loads((HERE / "rewrites_with_titles.json").read_text(encoding="utf-8"))

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def search(queries):
    # one score per chunk: shared words, added up over every wording of the question
    scored = [(sum(len(words(q) & words(c)) for q in queries), c) for c in chunks]
    return max(scored, key=lambda s: s[0]), scored

tests = [
    ("How many days do I have to return an e-book?", "Returns"),
    ("How long is my account locked after failed login attempts?", "Login"),
    ("When is the staging site reset?", "Test site"),
    ("How much does express shipping cost?", "Shipping"),
    ("How long is a voucher valid?", "Gift cards"),
    ("Can I swap a present card for money?", "Gift cards"),
]

def run(label, extra):
    right = 0
    print("==", label)
    for i, (question, want) in enumerate(tests):
        queries = [question] + (extra[i] if extra else [])
        (score, best), scored = search(queries)
        got = best.split(":")[0]
        right += got == want
        print("  ", "RIGHT" if got == want else "WRONG", "|", question, "->", got,
              "|", ", ".join(c.split(":")[0] + " " + str(s) for s, c in scored))
    print("   right chunk for", right, "of", len(tests))
    return right

run("No rewriting (naive RAG)", None)
for app in blind:
    run("Rewritten by " + app + ", told nothing about the documents", blind[app])
for app in titled:
    run("Rewritten by " + app + ", given the document titles", titled[app])
