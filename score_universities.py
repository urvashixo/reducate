"""Turns university_evidence.csv into results/universities.xlsx."""
import csv
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

WEIGHTS = {"programmes": 20, "sensitivity": 20, "ability": 20,
           "momentum": 15, "scale": 15, "quality": 10}
KEEP = 25


def total(scores, weights):
    return 100 * sum(scores[f] / 5 * w for f, w in weights.items()) / sum(weights.values())


def rank(universities, weights):
    return sorted(universities,
                  key=lambda n: (-total(universities[n]["scores"], weights), n))


def main():
    with open("university_evidence.csv", encoding="utf-8-sig", newline="") as f:
        evidence = list(csv.DictReader(f))

    universities = {}
    for line, row in enumerate(evidence, 2):
        if not row["score"].strip() or not row["evidence"].strip():
            sys.exit(f"Line {line}: fill in score and evidence for {row['university']}")
        feature, score = row["feature"], float(row["score"])
        if feature not in WEIGHTS or not 0 <= score <= 5:
            sys.exit(f"Line {line}: unknown feature or score outside 0 to 5")
        missing = row["evidence"].strip().lower() == "not found"
        if not missing and not row["url"].startswith("http"):
            sys.exit(f"Line {line}: a score needs a source link")
        u = universities.setdefault(row["university"], {
            "state": row["state"], "type": row["type"], "scores": {}, "missing": 0})
        if feature in u["scores"]:
            sys.exit(f"Line {line}: {feature} is repeated for {row['university']}")
        u["scores"][feature] = score
        u["missing"] += missing
    for name, u in universities.items():
        if set(u["scores"]) != set(WEIGHTS):
            sys.exit(f"{name}: missing {set(WEIGHTS) - set(u['scores'])}")

    # Raise and lower each weight by a quarter. Does the top five survive?
    tests = [{**WEIGHTS, f: w * change} for f, w in WEIGHTS.items()
             for change in (0.75, 1.25)]
    top_fives = [rank(universities, w)[:5] for w in tests]
    order = rank(universities, WEIGHTS)

    book = Workbook()
    sheet = book.active
    sheet.title = "Ranking"
    sheet.append(["Rank", "University", "State", "Type", "Total /100", *WEIGHTS,
                  "Facts not found", f"In top 5 (of {len(tests)} weight tests)"])
    for place, name in enumerate(order[:KEEP], 1):
        u = universities[name]
        sheet.append([place, name, u["state"], u["type"],
                      round(total(u["scores"], WEIGHTS), 1),
                      *[u["scores"][f] for f in WEIGHTS], u["missing"],
                      sum(name in top for top in top_fives)])

    weights = book.create_sheet("Weights")
    weights.append(["Feature", "Weight"])
    for item in WEIGHTS.items():
        weights.append(item)

    sources = book.create_sheet("Evidence")
    sources.append(list(evidence[0]))
    for row in evidence:
        sources.append([float(v) if k == "score" else v for k, v in row.items()])

    for page in book:
        page.freeze_panes = "A2"
        for cell in page[1]:
            cell.font = Font(bold=True)
        for column in page.columns:
            longest = max(len(str(c.value or "")) for c in column)
            page.column_dimensions[column[0].column_letter].width = min(longest + 2, 50)
            for cell in column:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
    Path("results").mkdir(exist_ok=True)
    book.save("results/universities.xlsx")
    print(f"Scored {len(universities)}, kept {min(KEEP, len(order))}.")
    print("Top five:", ", ".join(order[:5]))


if __name__ == "__main__":
    main()
