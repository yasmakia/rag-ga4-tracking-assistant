# RAG GA4 & GTM Tracking Assistant — Retrieval-Augmented Generation with Claude

[![Evaluate RAG](https://github.com/yasmakia/rag-ga4-tracking-assistant/actions/workflows/evaluate.yml/badge.svg)](https://github.com/yasmakia/rag-ga4-tracking-assistant/actions/workflows/evaluate.yml)

A **RAG (Retrieval-Augmented Generation)** assistant that answers Google Analytics 4 (GA4) and Google Tag Manager (GTM) tracking questions, built with Python, Claude, embeddings and a ChromaDB vector database, and evaluated on 20 test questions.

**🔗 Live demo:** [rag-ga4-tracking-assistant.streamlit.app](https://rag-ga4-tracking-assistant.streamlit.app/)

**📝 Article:** [I built a RAG assistant that answers GA4 and GTM tracking questions](https://dev.to/yasmakia/i-built-a-rag-assistant-that-answers-ga4-and-gtm-tracking-questions-3pkm) (dev.to)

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
| Interface | Streamlit, deployed on Streamlit Community Cloud |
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
| Hit@1 (right source ranked first) | **95%** (19/20) |
| Hit@4 (right source in the top 4) | **100%** (20/20) |
| MRR (mean reciprocal rank) | **0.97** |

Retrieval metrics are computed automatically by GitHub Actions on every push (see the badge above). The only question not ranked first ("Why should I push ecommerce null to the data layer?") retrieved the right source in 2nd position, because the topic is also covered in the data layer notes.

## Deploy the demo (Streamlit Community Cloud)

1. On [share.streamlit.io](https://share.streamlit.io), create an app from this repository with `app.py` as the main file (Python 3.11).
2. In *Advanced settings → Secrets*, add `ANTHROPIC_API_KEY = "..."` (never in the code).
3. Cost protection is built in: 10 questions per visitor session, 200 questions per day globally, answers capped at 600 tokens. Also set a monthly spend limit in the Anthropic console.

## Limitations and next steps

- The knowledge base is a curated set of notes, not the full official documentation.
- Next steps: hybrid search (BM25 + embeddings), re-ranking, a French knowledge base, and LLM-as-judge evaluation.

## Author

**Yasmine Makia** — Digital Product Owner, former full-stack developer, web analytics & data.
