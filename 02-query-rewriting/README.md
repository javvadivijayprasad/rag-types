# 02 · Query rewriting

Rewrite the question before searching. This is the code from episode 2 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 02-query-rewriting
python query_rewriting.py
```

You should see the same lines as `expected_output.txt`.

## What it does

1. Takes each question plus two rewrites of it.
2. Searches with every wording and adds up the scores for each chunk.
3. Keeps the single best chunk, as in episode 1.

The rewrites are not generated when you run the script. They are the real replies I got from ChatGPT, Claude and Gemini on 18 Dec 2026, saved in two files:

- `rewrites_blind.json`: the apps were told only that these are a small shop's help documents.
- `rewrites_with_titles.json`: the prompt also listed the document titles.

## What to look at

| Rewrites from | Right chunk |
|---|---|
| none (episode 1) | 4 of 6 |
| ChatGPT, told nothing | 5 of 6 |
| Claude, told nothing | 4 of 6 |
| Gemini, told nothing | 5 of 6 |
| ChatGPT, given the titles | 5 of 6 |
| Claude, given the titles | 6 of 6 |
| Gemini, given the titles | 6 of 6 |

- Told nothing, no app turned "voucher" into "gift card". They wrote coupon, discount code and promo code.
- Rewriting can break a question that passed: with Claude's first rewrites, "express shipping" went to the Login chunk.
- ChatGPT wrote "gift card" in the second run and still missed, because small words like "is" and "the" matched other chunks.

## Try it yourself

Ask a model to rewrite the six questions with your own prompt, paste its replies into a new JSON file in the same shape, and run it through `run()`.

This is a teaching demo. It counts words so every score is visible.
