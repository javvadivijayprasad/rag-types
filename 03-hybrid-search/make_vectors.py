"""Makes vectors.json. You do NOT need to run this: vectors.json is already in the folder.
To run it yourself:  pip install spacy
                     python -m spacy download en_core_web_md"""
import json
from pathlib import Path
import spacy

HERE = Path(__file__).parent
nlp = spacy.load("en_core_web_md")

def vector(text):
    # the "meaning" of a text: the average of its word vectors, skipping small words like "the"
    doc = nlp(text)
    vecs = [t.vector for t in doc if t.has_vector and not t.is_stop and not t.is_punct]
    return [round(float(x), 4) for x in sum(vecs) / len(vecs)]

texts = (HERE / "docs.txt").read_text(encoding="utf-8").strip().split("\n")
texts += [line.split(" | ")[0] for line in (HERE / "questions.txt").read_text(encoding="utf-8").strip().split("\n")]
(HERE / "vectors.json").write_text(json.dumps({t: vector(t) for t in texts}), encoding="utf-8")
print("saved", len(texts), "vectors")
