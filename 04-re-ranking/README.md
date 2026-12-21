# 04 · Re-ranking

The search brings back three chunks, and a second step puts the best one on top. This is the code from episode 4 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 04-re-ranking
python rerank.py
```

You should see the same lines as `expected_output.txt`.

## What it does

1. **Search.** The word search from episode 1, but it keeps the best three chunks instead of one. These are the candidates.
2. **Re-rank.** A model reads the question and the three candidates and sends back a new order, like `B, A, C`.
3. The chunk now on top is the one that would go to the model.

The re-ranking is not done when you run the script. The orders are the real replies I got from ChatGPT, Claude and Gemini on 20 Dec 2026, one run each, saved in `rerank_replies.json`. The exact prompt I sent is in `rerank_prompt.txt`.

The documents and questions are the same as episode 3: six documents, eight questions.

## What to look at

| Who chose the top chunk | Right chunk on top |
|---|---|
| Search only | 6 of 8 |
| Search + ChatGPT | 8 of 8 |
| Search + Claude | 8 of 8 |
| Search + Gemini | 8 of 8 |

- The search had the wrong chunk on top for "voucher" and "present card". In both cases Gift cards was in the top three, and all three apps moved it to first place.
- The apps agreed on first place every time. They did not always agree on second and third.
- The last lines of the output show the limit. Keep three candidates and the right chunk is in the list for 8 of 8 questions. Keep two and it is 7 of 8: for "present card" the right chunk was third, so no re-ranker could pick it.

This was an easy test: one clearly right chunk among three short ones. Real candidates are longer and closer to each other.

## Try it yourself

- Change `keep=3` in `rerank.py` and see which questions lose their right chunk.
- Send `rerank_prompt.txt` to a model yourself, add its reply to `rerank_replies.json` under a new name, and run again.
- Real systems often use a small cross-encoder model for this step instead of a large language model.

This is a teaching demo. It is not production code.
