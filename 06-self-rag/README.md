# 06 · Self-RAG

The model decides when to search, and judges its own answer. This is the code from episode 6 of **RAG Types in Plain Words**.

## Run it

You need Python 3.8 or newer. Nothing to install, no API key.

```
cd 06-self-rag
python self_rag.py
```

You should see the same lines as `expected_output.txt`.

## What it does

1. **Decide.** The model reads the question and the document titles and says SEARCH or NO SEARCH.
2. **Search.** On SEARCH, the word search from episode 4 brings back the best three chunks.
3. **Answer.** The model names the relevant chunks and answers from those, or writes "NOT IN THE DOCUMENTS".
4. **Judge.** The model grades its own answer: supported FULLY, PARTLY or NO, and useful from 1 to 5.

The model steps are not done when you run the script. They are the real replies I got from ChatGPT, Claude and Gemini on 29 Dec 2026, one run each, in temporary or incognito chats:

- `decide_prompt.txt` and `decide_replies.json`: step 1, for all twelve questions.
- `answer_prompt.txt` and `answer_replies.json`: steps 3 and 4, for the ten questions about the shop, in a new chat.

The documents are the six from episodes 3 to 5. The questions are the nine from episode 5 plus three new ones: two that need no documents ("What is 15 percent of 60 pounds?", "What is the capital of Canada?") and one that the documents answer only in part ("How much does express shipping cost, and can I track it?").

`questions.txt` has three fields per line: the question, the right document, and a short phrase a right answer must contain. That phrase check is simple on purpose. Read the answers yourself as well.

## What to look at

| | Right decision | Right answer |
|---|---|---|
| Search alone (right document first) | always searches | 7 of 10 |
| ChatGPT | 12 of 12 | 9 of 10 |
| Claude | 12 of 12 | 10 of 10 |
| Gemini | 12 of 12 | 9 of 10 |

- **The decision.** All three apps said NO SEARCH for the two general questions and SEARCH for the ten shop questions. A system that always searches brings back the Returns chunk for the percent question, because that chunk also says "percent".
- **"Do you ship to Canada?"** All three wrote NOT IN THE DOCUMENTS, supported NO, useful 1.
- **The mixed question.** All three gave the price and said tracking is not stated. The grades differ: ChatGPT FULLY and 5, Claude FULLY and 3, Gemini PARTLY and 3. The same answer got three different grades.
- **"voucher".** The Gift cards chunk was among the three. ChatGPT and Gemini still wrote NOT IN THE DOCUMENTS. Claude answered with a condition: "If your voucher is a gift card, it is valid for 24 months". For "present card", all three answered from Gift cards.
- **"Why was my payment refused?"** Claude gave the card-declined line but rated its own answer 2 of 5, because the document gives no reason.

This was a small test. It is a teaching demo, not a benchmark.

## How this differs from the paper

In the original Self-RAG paper, a specially trained model writes these judgments itself as "reflection tokens" while it generates, and it can answer from each passage separately and keep the best. Here an ordinary chat app does the same four steps from two prompts.

## Try it yourself

- Add a general question to `questions.txt` with `(no search needed)` as its right document, and send the decide prompt to a model.
- Send the same answer prompt to the same model twice and compare the grades.
- Send the prompts to another model and add its replies to the two JSON files under a new name.

This is a teaching demo. It is not production code.
