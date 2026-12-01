"""RAG (Retrieval-Augmented Generation) pipeline for GA4 & GTM tracking questions.

1. Chunk the Markdown knowledge base by section (## headings).
2. Embed the chunks and store them in a ChromaDB vector database.
3. Retrieve the most relevant chunks for a question.
4. Ask Claude to answer using only those chunks, citing sources.
"""
from __future__ import annotations

import os
import re
import sys

# Streamlit Community Cloud ships an old SQLite; ChromaDB needs >= 3.35.
try:
    __import__("pysqlite3")
    sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
except ImportError:
    pass
from dataclasses import dataclass
from pathlib import Path

KB_DIR = Path(__file__).parent / "knowledge_base"
DB_DIR = Path(__file__).parent / ".chroma"
COLLECTION = "ga4_gtm_docs"
MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-4-5")
TOP_K = 4

SYSTEM_PROMPT = (
    "You are an expert in Google Analytics 4 and Google Tag Manager tracking. "
    "Answer the question using ONLY the context passages provided. "
    "Cite the passages you use with their number, like [1] or [2]. "
    "If the context does not contain the answer, say you don't know. "
    "Answer in the same language as the question. Be concise and practical."
)


@dataclass
class Chunk:
    id: str
    text: str
    source: str
    section: str


def load_chunks(kb_dir: Path = KB_DIR) -> list[Chunk]:
    """Split each Markdown file into one chunk per '## ' section."""
    chunks: list[Chunk] = []
    for path in sorted(kb_dir.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        title_match = re.search(r"^# (.+)$", content, re.M)
        title = title_match.group(1).strip() if title_match else path.stem
        for i, part in enumerate(re.split(r"^## ", content, flags=re.M)[1:]):
            section, _, body = part.partition("\n")
            text = f"{title} - {section.strip()}\n{body.strip()}"
            chunks.append(Chunk(f"{path.stem}-{i}", text, path.name, section.strip()))
    return chunks


def get_collection(rebuild: bool = False):
    """Return the ChromaDB collection, indexing the knowledge base if needed."""
    import chromadb
    from chromadb.utils import embedding_functions

    client = chromadb.PersistentClient(path=str(DB_DIR))
    embed = embedding_functions.DefaultEmbeddingFunction()  # all-MiniLM-L6-v2 (local, free)
    if rebuild:
        try:
            client.delete_collection(COLLECTION)
        except Exception:
            pass
    collection = client.get_or_create_collection(
        COLLECTION, embedding_function=embed, metadata={"hnsw:space": "cosine"}
    )
    if collection.count() == 0:
        chunks = load_chunks()
        collection.add(
            ids=[c.id for c in chunks],
            documents=[c.text for c in chunks],
            metadatas=[{"source": c.source, "section": c.section} for c in chunks],
        )
    return collection


def retrieve(question: str, k: int = TOP_K, collection=None) -> list[dict]:
    collection = collection or get_collection()
    res = collection.query(query_texts=[question], n_results=k)
    return [
        {"text": doc, "source": meta["source"], "section": meta["section"], "distance": dist}
        for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]


def build_prompt(question: str, passages: list[dict]) -> str:
    context = "\n\n".join(
        f"[{i}] (source: {p['source']} - {p['section']})\n{p['text']}"
        for i, p in enumerate(passages, 1)
    )
    return f"Context:\n{context}\n\nQuestion: {question}"


def answer(question: str, k: int = TOP_K, max_tokens: int = 600) -> dict:
    """Full RAG: retrieve passages then generate a grounded answer with Claude."""
    import anthropic

    passages = retrieve(question, k)
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    msg = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(question, passages)}],
    )
    text = "".join(block.text for block in msg.content if block.type == "text")
    return {"answer": text, "sources": passages}


if __name__ == "__main__":
    import sys

    q = " ".join(sys.argv[1:]) or "Why don't my GA4 event parameters show up in reports?"
    result = answer(q)
    print(result["answer"], "\n\nSources:")
    for i, s in enumerate(result["sources"], 1):
        print(f"  [{i}] {s['source']} - {s['section']}")
