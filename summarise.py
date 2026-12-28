"""Makes results/summary.md and results/evaluation.xlsx from the marked runs."""
import csv
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

RESULTS = Path("results")


def read(mode):
    with open(RESULTS / f"run_{mode}.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r["correct"] not in ("0", "1") or r["made_up"] not in ("0", "1"):
            sys.exit(f"{mode}, question {r['id']}: mark correct and made_up as 0 or 1")
    return rows


def share(rows, column):
    hits = sum(int(r[column]) for r in rows)
    return f"{hits}/{len(rows)} ({100 * hits / len(rows):.0f}%)"


def metrics(rows):
    def kind(t):
        return [r for r in rows if r["type"] == t]
    return [
        ("Accuracy, all", share(rows, "correct")),
        ("Accuracy, easy", share(kind("easy"), "correct")),
        ("Accuracy, hard", share(kind("hard"), "correct")),
        ("Correct refusals, absent", share(kind("absent"), "correct")),
        ("Made something up", share(rows, "made_up")),
        ("Right page found", share([r for r in rows if r["page_hit"] != ""], "page_hit")),
        ("Average response time", f"{sum(float(r['seconds']) for r in rows) / len(rows):.1f} s"),
        ("Peak memory", f"{max(float(r['memory_mb']) for r in rows) / 1000:.1f} GB"),
    ]


def main():
    before, after = read("vector"), read("hybrid")
    table = [("Measure", "Before: meaning only", "After: meaning + keywords")]
    table += [(a[0], a[1], b[1]) for a, b in zip(metrics(before), metrics(after))]

    lines = ["| " + " | ".join(row) + " |" for row in table]
    lines.insert(1, "|---|---|---|")
    text = "\n".join(lines) + "\n"
    (RESULTS / "summary.md").write_text(text, encoding="utf-8")
    print(text)

    book = Workbook()
    sheet = book.active
    sheet.title = "Summary"
    for row in table:
        sheet.append(row)
    for name, rows in (("Before - vector", before), ("After - hybrid", after)):
        page = book.create_sheet(name)
        page.append(list(rows[0]))
        for r in rows:
            page.append([float(v) if k in ("id", "page_hit", "seconds", "memory_mb",
                         "correct", "made_up") and v != "" else v for k, v in r.items()])
    for page in book:
        page.freeze_panes = "A2"
        for cell in page[1]:
            cell.font = Font(bold=True)
        for column in page.columns:
            longest = max(len(str(c.value or "")) for c in column)
            page.column_dimensions[column[0].column_letter].width = min(longest + 2, 50)
            for cell in column:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
    book.save(RESULTS / "evaluation.xlsx")


if __name__ == "__main__":
    main()
