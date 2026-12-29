# RAG Types in Plain Words

Code for the YouTube series **RAG Types in Plain Words** by Vijay (TestForge AI). Each episode explains one type of RAG: its architecture, how to build it, what it is for, and its advantages and disadvantages. Each folder here holds the small demo that episode runs.

Every demo uses the same small set of shop documents, so you can compare the types on the same questions. Episode 3 adds one document, "Error codes".

| # | Type | Folder | Status |
|---|---|---|---|
| 1 | Naive (basic) RAG | [`01-naive-rag`](01-naive-rag) | Ready |
| 2 | Query rewriting | [`02-query-rewriting`](02-query-rewriting) | Ready |
| 3 | Hybrid search | [`03-hybrid-search`](03-hybrid-search) | Ready |
| 4 | Re-ranking | [`04-re-ranking`](04-re-ranking) | Ready |
| 5 | Corrective RAG | [`05-corrective-rag`](05-corrective-rag) | Ready |
| 6 | Self-RAG | [`06-self-rag`](06-self-rag) | Ready |
| 7 | Graph RAG | `07-graph-rag` | Coming |
| 8 | Agentic RAG | `08-agentic-rag` | Coming |
| 9 | Multimodal RAG | `09-multimodal-rag` | Coming |

## Run a demo

You need Python 3.8 or newer. The demos so far need nothing else: no packages and no API key.

```
git clone https://github.com/javvadivijayprasad/rag-types.git
cd rag-types/01-naive-rag
python naive_rag.py
```

## About these demos

They are teaching demos, kept short so you can read every line. They are not production code.

## Contribute

Found a bug, or want to add a question that breaks a demo? Open an issue or a pull request. You can also write to jvijayprasad@gmail.com.

## Licence

MIT. See [LICENSE](LICENSE).
