# 03 · Hybrid search

Run two searches, a word search and a meaning search, and join their rankings. This is the code from episode 3 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 03-hybrid-search
python hybrid_search.py
```

You should see the same lines as `expected_output.txt`.

## What it does

1. **Word search.** Counts the words the question shares with each chunk, as in episode 1.
2. **Meaning search.** Compares the question's vector with each chunk's vector (cosine similarity). The vectors are already saved in `vectors.json`.
3. **Fusion.** Reciprocal rank fusion: each search gives a chunk `1 / (60 + its rank)`. The two numbers are added and the highest total wins.

The documents are the five from episodes 1 and 2 plus one new one, "Error codes". The eight questions are in `questions.txt`, each with the document that holds its answer.

## What to look at

| Search | Right chunk |
|---|---|
| Words | 6 of 8 |
| Meaning | 7 of 8 |
| Hybrid | 8 of 8 |

- "How long is a voucher valid?" beats both searches on their own. The word search has a three-way tie and keeps Login. The meaning search picks Error codes.
- Hybrid gets it right because Gift cards is joint first in the word search and second in the meaning search. No other chunk is near the top in both.
- The win is narrow. Add one more similar document and it could flip.
- The e-book question is still a tie in the word search, kept right by list order, as in episode 1.

## Where the vectors come from

`make_vectors.py` made `vectors.json`. You do not need to run it. If you want to, or you want to add your own questions:

```
pip install spacy
python -m spacy download en_core_web_md
python make_vectors.py
```

A text's vector is the average of its word vectors from spaCy's `en_core_web_md` model, skipping small words like "the". Real systems use sentence embedding models, which are stronger. I used word vectors because they are free, small and easy to explain.

## Try it yourself

Add a line to `docs.txt` or `questions.txt`, run `make_vectors.py`, then run `hybrid_search.py` again. Try a document that is close to Gift cards and see if voucher still wins.

This is a teaching demo. It is not production code.
