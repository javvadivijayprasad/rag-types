# 01 · Naive (basic) RAG

One search, one chunk, one answer. This is the code from episode 1 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 01-naive-rag
python naive_rag.py
```

You should see the same lines as `expected_output.txt`, ending with:

```
Right chunk for 4 of 6 questions
```

## What it does

1. Reads five short shop documents from `docs.txt` (one chunk per line).
2. For each question, counts the words it shares with each chunk.
3. Keeps the single chunk with the highest count. That chunk is what a model would be given.

## What to look at

- **The tie.** "How many days do I have to return an e-book?" scores Returns 2 and Shipping 2. The code keeps the first one, which happens to be right.
- **The two misses.** "voucher" and "present card" never match the document's words "gift cards", so the search hands over the wrong chunk.

## Try it yourself

Add your own question to the `tests` list with the name of the document that holds the answer, then run it again. Ask the same thing three ways: the document's words, everyday words, and a wrong word.

This is a teaching demo. It counts words so every score is visible. Real systems usually search with embeddings in a vector store.
