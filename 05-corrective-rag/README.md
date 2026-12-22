# 05 · Corrective RAG

Check the search result, and search again when it is not good enough. This is the code from episode 5 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 05-corrective-rag
python corrective_rag.py
```

You should see the same lines as `expected_output.txt`.

## What it does

1. **Search.** The word search from episode 1 picks one chunk.
2. **Check.** A model reads the question and the chunk and says YES or NO: does this chunk hold the answer?
3. **Correct.** On NO, the model writes a new search query and the search runs again.
4. **Check again.** On a second NO the system stops and reports "not in the documents".

The checks are not done when you run the script. They are the real replies I got from ChatGPT, Claude and Gemini on 20 Dec 2026, one run each:

- `check_prompt_round1.txt` and `check_replies_round1.json`: the first check of all nine questions.
- `check_prompt_round2.txt` and `check_replies_round2.json`: the second check, for the three questions that got NO.

The documents are the six from episodes 3 and 4. The questions are the same eight plus one new one, "Do you ship to Canada?", which no document answers.

## What to look at

| | Right result |
|---|---|
| Search only | 6 of 9 |
| With ChatGPT as the checker | 9 of 9 |
| With Claude as the checker | 9 of 9 |
| With Gemini as the checker | 9 of 9 |

- "voucher" and "present card": the search picked the wrong chunk, every app said NO, wrote a query with "gift card" in it, and the second search found Gift cards.
- "Do you ship to Canada?": the search picked Shipping, because a search always picks something. Every app said NO twice, so the result is "not in the documents". That is the right result.
- For ChatGPT and Claude, the new voucher query tied between Gift cards and Error codes ("card" matches "the card was declined"). Gift cards won only because it comes first in the list.
- In episode 1, the same three apps were asked to answer the voucher question from the Gift cards chunk and said "Not in the document". Here, asked only to check the chunk, they said YES. The wording of the prompt changes the verdict, so test your checker prompt on its own.

This was a small, easy test. It is a teaching demo, not a benchmark.

## Try it yourself

- Add a question with no answer to `questions.txt`, with `(not in the documents)` as its right result, and see what a search-only system does with it.
- Send the two prompts to a model yourself and add its replies to the two JSON files under a new name.
- In the original Corrective RAG paper the correction step is a web search. Here it is a second search of the same documents.

This is a teaching demo. It is not production code.
