# RAG GA4 & GTM Tracking Assistant — Retrieval-Augmented Generation with Claude

A **RAG (Retrieval-Augmented Generation)** assistant that answers Google Analytics 4 (GA4) and Google Tag Manager (GTM) tracking questions, built with Python, Claude, embeddings and a ChromaDB vector database, and evaluated on 20 test questions.

**🔗 Live demo:** _coming soon (Hugging Face Spaces)_

## What it does

Ask a tracking question such as *"Why don't my event parameters appear in GA4 reports?"* and the assistant:

1. **Retrieves** the most relevant passages from a curated GA4 / GTM knowledge base (semantic search with embeddings in ChromaDB).
2. **Generates** a concise answer with Claude, using only those passages.
3. **Cites its sources**, so every answer can be checked.

Topics covered: GA4 event model, custom dimensions, key events and ecommerce, the GTM data layer, tags / triggers / variables, Consent Mode v2, and troubleshooting (DebugView, duplicate page views, `(not set)`, self-referrals).

## Architecture

```
Markdown knowledge base ──► chunking by section ──► embeddings (all-MiniLM-L6-v2)
                                                        │
                                                        ▼
User question ──► embedding ──► ChromaDB similarity search (top 4)
                                                        │
                                                        ▼
                                   Claude + grounded prompt ──► answer with [n] citations
```

| Component | Choice |
|---|---|
| LLM | Claude (Anthropic API), model configurable with `CLAUDE_MODEL` |
| Embeddings | `all-MiniLM-L6-v2` (local, free, via ChromaDB) |
| Vector database | ChromaDB (persistent, cosine similarity) |
| Interface | Streamlit |
| Evaluation | 20 questions, Hit@1 / Hit@4 / MRR + answer keyword check |

## Project structure

```
rag.py                 # RAG pipeline: chunking, indexing, retrieval, generation
app.py                 # Streamlit web demo (with usage limits)
evaluate.py            # Evaluation on the test set
eval_questions.json    # 20 test questions with expected source and keywords
knowledge_base/        # GA4 & GTM documentation notes (Markdown)
```

## Run it locally

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"     # never commit your key
python rag.py "How do I track 50% scroll depth?"
streamlit run app.py
```

## Evaluation

The test set contains 20 real-world tracking questions, each with the knowledge-base file that should be retrieved and keywords the answer should contain.

```bash
python evaluate.py             # retrieval metrics (no API key needed)
python evaluate.py --generate  # + answer quality (uses the API)
```

| Metric | Result |
|---|---|
| Hit@1 (right source ranked first) | _run evaluate.py_ |
| Hit@4 (right source in the top 4) | _run evaluate.py_ |
| MRR | _run evaluate.py_ |
| Answers containing expected keywords | _run evaluate.py --generate_ |

## Deploy the demo on Hugging Face Spaces

1. Create a new Space with the **Streamlit** SDK and push these files.
2. In *Settings → Variables and secrets*, add `ANTHROPIC_API_KEY` as a **secret** (never in the code).
3. Cost protection is built in: 10 questions per visitor session, 200 questions per day globally, answers capped at 600 tokens. Also set a monthly spend limit in the Anthropic console.

## Limitations and next steps

- The knowledge base is a curated set of notes, not the full official documentation.
- Next steps: hybrid search (BM25 + embeddings), re-ranking, a French knowledge base, and LLM-as-judge evaluation.

## Author

**Yasmine Makia** — Digital Product Owner, former full-stack developer, web analytics & data.
