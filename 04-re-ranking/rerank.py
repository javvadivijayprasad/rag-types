"""Re-ranking RAG: the search brings back three chunks, a second step puts the best one on top.
A teaching demo, not production code. Plain Python, nothing to install."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
chunks = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
tests = [line.split(" | ") for line in (HERE / "questions.txt").read_text(encoding="utf-8").strip().split("\n")]
replies = json.loads((HERE / "rerank_replies.json").read_text(encoding="utf-8"))  # real app replies, saved
names = [c.split(":")[0] for c in chunks]

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def search(question, keep):
    # step 1: the word search from episode 1, but keep the best few chunks, not only one
    scores = [len(words(question) & words(c)) for c in chunks]
    order = sorted(range(len(chunks)), key=lambda i: -scores[i])  # equal scores stay in list order
    return [names[i] for i in order[:keep]]

def rerank(candidates, reply):
    # step 2: a model read the question and the candidates and sent back a new order, like "B, A, C"
    return [candidates["ABC".index(letter)] for letter in reply.split(", ")]

apps = [name for name in replies if name != "note"]
right = {"search only": 0, **{app: 0 for app in apps}}

for number, (question, want) in enumerate(tests):
    candidates = search(question, keep=3)
    right["search only"] += candidates[0] == want
    print("Q:", question, "| answer is in:", want)
    print("   %-12s %-34s %s" % ("search", ", ".join(candidates), "RIGHT" if candidates[0] == want else "WRONG on top"))
    for app in apps:
        order = rerank(candidates, replies[app][number])
        right[app] += order[0] == want
        print("   %-12s %-34s %s" % (app, ", ".join(order), "RIGHT" if order[0] == want else "WRONG on top"))
print()
for name, count in right.items():
    print("%-12s right chunk on top for %d of %d questions" % (name, count, len(tests)))

print()
for keep in (3, 2, 1):
    found = sum(want in search(question, keep) for question, want in tests)
    print("keep %d: the right chunk is among the candidates for %d of %d questions" % (keep, found, len(tests)))
