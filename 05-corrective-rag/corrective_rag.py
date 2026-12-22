"""Corrective RAG: check the search result, and search again when it is not good enough.
A teaching demo, not production code. Plain Python, nothing to install."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
chunks = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
tests = [line.split(" | ") for line in (HERE / "questions.txt").read_text(encoding="utf-8").strip().split("\n")]
round1 = json.loads((HERE / "check_replies_round1.json").read_text(encoding="utf-8"))  # real app replies, saved
round2 = json.loads((HERE / "check_replies_round2.json").read_text(encoding="utf-8"))
names = [c.split(":")[0] for c in chunks]
NOT_FOUND = "(not in the documents)"

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def search(query):
    # the word search from episode 1: one chunk comes back
    scores = [len(words(query) & words(c)) for c in chunks]
    return names[scores.index(max(scores))]

def corrective(app, number, question):
    picked = search(question)                       # 1. search
    check = round1[app][number]                     # 2. a model checked: does this chunk hold the answer?
    if check == "YES":
        return picked, "kept"
    new_query = check.split(" | ")[1]               # 3. NO: the model wrote a new search query
    picked = search(new_query)                      # 4. search again
    if round2[app][str(number + 1)] == "YES":       # 5. check again
        return picked, 'searched again with "%s"' % new_query
    return NOT_FOUND, 'searched again with "%s", still NO: say so' % new_query

apps = [name for name in round1 if name != "note"]
right = {"search only": 0, **{app: 0 for app in apps}}

for number, (question, want) in enumerate(tests):
    first = search(question)
    right["search only"] += first == want
    print("Q:", question, "| right result:", want)
    print("   %-12s %-24s %s" % ("search only", first, "RIGHT" if first == want else "WRONG"))
    for app in apps:
        result, how = corrective(app, number, question)
        right[app] += result == want
        print("   %-12s %-24s %-5s %s" % (app, result, "RIGHT" if result == want else "WRONG", how))
print()
for name, count in right.items():
    print("%-12s right result for %d of %d questions" % (name, count, len(tests)))
