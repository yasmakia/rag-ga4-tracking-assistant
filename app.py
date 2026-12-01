"""Streamlit demo for the GA4 & GTM RAG assistant."""
import json
import time
from datetime import date
from pathlib import Path

import streamlit as st

from rag import answer, get_collection

MAX_QUESTIONS_PER_SESSION = 10   # per visitor
MAX_QUESTIONS_PER_DAY = 200      # global cap to protect the API budget
COUNTER_FILE = Path("/tmp/rag_usage.json")

st.set_page_config(page_title="GA4 & GTM RAG Assistant", page_icon="📊")
st.title("📊 GA4 & GTM tracking assistant")
st.caption("RAG (Retrieval-Augmented Generation) demo · Python · Claude · ChromaDB")


@st.cache_resource
def collection():
    return get_collection()


def daily_count(increment: bool = False) -> int:
    today = str(date.today())
    try:
        data = json.loads(COUNTER_FILE.read_text())
    except Exception:
        data = {}
    if data.get("day") != today:
        data = {"day": today, "count": 0}
    if increment:
        data["count"] += 1
        COUNTER_FILE.write_text(json.dumps(data))
    return data["count"]


collection()
st.session_state.setdefault("asked", 0)

examples = [
    "Why don't my event parameters appear in GA4 reports?",
    "How do I track 50% scroll depth?",
    "What are the four Consent Mode v2 parameters?",
    "Why do I see duplicate page views?",
]
choice = st.selectbox("Try an example or write your own question:", [""] + examples)
question = st.text_input("Your question", value=choice, max_chars=300)

if st.button("Ask", type="primary") and question.strip():
    if st.session_state.asked >= MAX_QUESTIONS_PER_SESSION:
        st.warning("Demo limit reached for this session. Thanks for trying it!")
    elif daily_count() >= MAX_QUESTIONS_PER_DAY:
        st.warning("The daily demo quota is reached. Please come back tomorrow.")
    else:
        with st.spinner("Searching the knowledge base and generating the answer..."):
            start = time.time()
            try:
                result = answer(question.strip())
            except Exception as exc:  # never show a raw traceback to visitors
                print(f"RAG error: {exc!r}")
                st.error("The assistant is temporarily unavailable. Please try again later.")
                st.stop()
        st.session_state.asked += 1
        daily_count(increment=True)
        st.markdown(result["answer"])
        st.caption(f"Answered in {time.time() - start:.1f}s")
        st.subheader("Sources")
        for i, s in enumerate(result["sources"], 1):
            with st.expander(f"[{i}] {s['source']} — {s['section']}"):
                st.write(s["text"])
