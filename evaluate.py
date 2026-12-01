"""Evaluate the RAG assistant on the 20 test questions in eval_questions.json.

Retrieval metrics (free, no API key): Hit@1, Hit@K and MRR on the expected source file.
Answer metric (--generate, needs ANTHROPIC_API_KEY): share of answers containing the expected keywords.

Usage:
    python evaluate.py            # retrieval only
    python evaluate.py --generate # retrieval + answer quality
"""
import json
import sys

from rag import TOP_K, answer, get_collection, retrieve


def main(generate: bool = False) -> None:
    questions = json.load(open("eval_questions.json", encoding="utf-8"))
    collection = get_collection(rebuild=True)
    hit1 = hitk = rr = kw_ok = 0
    for q in questions:
        sources = [p["source"] for p in retrieve(q["question"], TOP_K, collection)]
        rank = sources.index(q["expected_source"]) + 1 if q["expected_source"] in sources else 0
        hit1 += rank == 1
        hitk += rank > 0
        rr += 1 / rank if rank else 0
        line = f"{'OK ' if rank else 'MISS'} rank={rank or '-'}  {q['question']}"
        if generate:
            text = answer(q["question"])["answer"].lower()
            ok = all(k.lower() in text for k in q["expected_keywords"])
            kw_ok += ok
            line += f"  | answer {'OK' if ok else 'KO'}"
        print(line)

    n = len(questions)
    print(f"\nQuestions: {n}")
    print(f"Hit@1: {hit1 / n:.0%}   Hit@{TOP_K}: {hitk / n:.0%}   MRR: {rr / n:.2f}")
    if generate:
        print(f"Answers containing expected keywords: {kw_ok / n:.0%}")


if __name__ == "__main__":
    main(generate="--generate" in sys.argv)
