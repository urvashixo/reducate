"""Usage: python evaluate.py vector   then   python evaluate.py hybrid"""
import csv
import sys
from pathlib import Path

import ollama
import psutil

from rag import ask, load

FIELDS = ["id", "type", "question", "expected_answer", "expected_page",
          "answer", "retrieved_pages", "page_hit", "seconds", "memory_mb",
          "correct", "made_up", "notes"]


def memory_mb():
    models = sum(m.size or 0 for m in ollama.ps().models)
    return (models + psutil.Process().memory_info().rss) / 1e6


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("vector", "hybrid"):
        sys.exit(__doc__)
    mode = sys.argv[1]
    out = Path("results") / f"run_{mode}.csv"
    if out.exists() and "--force" not in sys.argv:
        sys.exit(f"{out} exists and may hold your marks. Add --force to replace it.")
    out.parent.mkdir(exist_ok=True)

    with open("questions.csv", encoding="utf-8-sig", newline="") as f:
        questions = list(csv.DictReader(f))
    counts = {t: sum(q["type"] == t for q in questions)
              for t in ("easy", "hard", "absent")}
    if counts != {"easy": 10, "hard": 10, "absent": 5}:
        sys.exit(f"Need 10 easy, 10 hard, 5 absent. Found {counts}")

    blank = [q["id"] for q in questions
             if not q["question"].strip() or not q["expected_answer"].strip()]
    if blank:
        sys.exit(f"Write the question and expected answer for: {', '.join(blank)}")

    db = load()
    ask("What is this document about?", db, mode)      # warm-up, not counted

    rows = []
    for q in questions:
        result = ask(q["question"], db, mode)
        pages = {str(h["page"]) for h in result["hits"]}
        expected = {p.strip() for p in q["expected_page"].split(";") if p.strip()}
        rows.append({
            **{k: q[k] for k in FIELDS[:5]},
            "answer": result["answer"],
            "retrieved_pages": ";".join(sorted(pages, key=int)),
            "page_hit": int(expected <= pages) if expected else "",
            "seconds": round(result["seconds"], 2),
            "memory_mb": round(memory_mb()),
            "correct": "", "made_up": "", "notes": "",
        })
        print(f"{q['id']}: {result['seconds']:.1f}s")

    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {out}. Now fill in 'correct' and 'made_up' with 1 or 0.")


if __name__ == "__main__":
    main()
