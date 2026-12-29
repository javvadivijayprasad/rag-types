"""Self-RAG: the model decides when to search, and judges its own answer.
A teaching demo, not production code. Plain Python, nothing to install."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
chunks = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
tests = [line.split(" | ") for line in (HERE / "questions.txt").read_text(encoding="utf-8").strip().split("\n")]
decide = json.loads((HERE / "decide_replies.json").read_text(encoding="utf-8"))   # real app replies, saved
answer = json.loads((HERE / "answer_replies.json").read_text(encoding="utf-8"))
names = [c.split(":")[0] for c in chunks]

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def search(question, keep=3):
    # the word search from episode 4: the best three chunks come back
    scores = [len(words(question) & words(c)) for c in chunks]
    order = sorted(range(len(chunks)), key=lambda i: -scores[i])
    return [names[i] for i in order[:keep]]

def self_rag(app, number, question):
    if decide[app][number] == "NO SEARCH":          # 1. the model decided: no documents needed
        return None
    candidates = search(question)                   # 2. search, top three
    letters, text, supported, useful = answer[app][str(number + 1)]   # 3. answer, 4. judge the answer
    relevant = [candidates["ABC".index(x)] for x in letters.split(", ") if x != "NONE"]
    return relevant, text, supported, useful

apps = [name for name in decide if name != "note"]
right_decision = {app: 0 for app in apps}
right_answer = {app: 0 for app in apps}
top_one = 0
searched = [t for t in tests if t[1] != "(no search needed)"]

for number, (question, want_doc, key) in enumerate(tests):
    need = want_doc != "(no search needed)"
    print("Q%d: %s" % (number + 1, question))
    if need:
        first = search(question, 1)[0]
        top_one += first == want_doc
        print("   search alone, first document: %s" % first)
    for app in apps:
        result = self_rag(app, number, question)
        right_decision[app] += (result is not None) == need
        if result is None:
            print("   %-8s NO SEARCH" % app)
            continue
        relevant, text, supported, useful = result
        ok = key.lower() in text.lower()
        right_answer[app] += ok
        print("   %-8s SEARCH | relevant: %s | supported: %s | useful: %d | %s" % (app, ", ".join(relevant) or "none", supported, useful, "RIGHT" if ok else "WRONG"))
        print("            %s" % text)
print()
print("search alone  right document first for %d of %d questions that need the documents" % (top_one, len(searched)))
for app in apps:
    print("%-8s      right decision for %d of %d, right answer for %d of %d" % (app, right_decision[app], len(tests), right_answer[app], len(searched)))
