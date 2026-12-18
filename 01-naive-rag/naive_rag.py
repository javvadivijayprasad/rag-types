"""Naive (basic) RAG: one search, one chunk. A teaching demo, not production code."""
import re
from pathlib import Path

DOCS = Path(__file__).with_name("docs.txt")
chunks = DOCS.read_text(encoding="utf-8").strip().split("\n")

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def search(question):
    # Naive RAG: count shared words, keep the single best chunk
    scored = [(len(words(question) & words(c)), c) for c in chunks]
    return max(scored, key=lambda s: s[0]), scored

tests = [
    ("How many days do I have to return an e-book?", "Returns"),
    ("How long is my account locked after failed login attempts?", "Login"),
    ("When is the staging site reset?", "Test site"),
    ("How much does express shipping cost?", "Shipping"),
    ("How long is a voucher valid?", "Gift cards"),
    ("Can I swap a present card for money?", "Gift cards"),
]

right = 0
for question, want in tests:
    (score, best), scored = search(question)
    got = best.split(":")[0]
    right += got == want
    print("Q:", question)
    print("   scores:", ", ".join(c.split(":")[0] + " " + str(s) for s, c in scored))
    print("   picked:", got, "| answer is in:", want, "|", "RIGHT" if got == want else "WRONG")
print()
print("Right chunk for", right, "of", len(tests), "questions")
