# Project Brief: Offline Document Assistant

**Assignment 1, AI and Data Science Intern**

This file holds everything needed to build, test and submit the project. It can be given to a teammate or to an AI coding assistant.

---

## 0. Fill this in first

| Item | Value |
|---|---|
| Company name and website | Reducate, reducate.ai |
| Company product this work should fit | `[FILL IN]` |
| My name | Urvashi |
| Laptop (OS, RAM, GPU if any) | Lenovo IdeaPad Pro 5, `[FILL IN: Windows version and RAM, from Settings > System > About]` |
| Document chosen (title, public link, pages) | AICTE model curriculum for B.Tech in AI and Data Science, `[FILL IN: link and page count]` |
| Submission deadline and method | 28 December 2026, `[FILL IN: exact time and how to submit]` |
| Required file names, if the company gave any | `[FILL IN]` |

### Rules for whoever does the work

1. **Never invent a number, source, test result or university fact.** If something is unknown, write `not found` or leave the placeholder.
2. **Never use a paid API or a cloud model** inside the assistant. Everything runs on the laptop.
3. **Use a model with fewer than 4 billion parameters** and an open source licence.
4. **Change only one thing** between the first and second test runs.
5. **Work in the order of Section 3** and meet each "Done when" check before moving on.

### Work the candidate must do personally

An AI assistant may write code, format files and check work. It must not do these:

- [ ] Write the 25 test questions (the brief says "yourself")
- [ ] Mark the 50 answers by hand (25 questions, two runs)
- [ ] Choose the final university weights and defend the top five
- [ ] Explain the three worst failures in their own words
- [ ] Record the video
- [ ] Write the time spent and the week-one plan

---

## 1. What we are building

A question answering assistant over one public PDF of at least 40 pages. It runs with Wi-Fi off, shows the pages it used, and says "Not found in the document." when it cannot answer.

### Requirements

| Part | Requirement | Where it is met |
|---|---|---|
| A1 | Open source model under 4B parameters, run locally | `rag.py`, Ollama |
| A2 | Answers questions over one public document of 40+ pages | `data/syllabus.pdf` |
| A3 | Shows the page or passage for each answer | `app.py` |
| B1 | 25 questions: 10 easy, 10 hard, 5 not in the document | `questions.csv` |
| B2 | Accuracy, average time, memory, made-up rate | `evaluate.py`, `summarise.py` |
| B3 | One change, run again, before and after table | `results/summary.md` |
| B4 | Three worst failures and next fixes | `results/failures.md` |
| C | 25 private universities scored on public data | `score_universities.py` |
| D | 3 minute pitch and demo video | Link in README |
| Submit | Repository, two sheets, video, one page note | Section 10 |

### Marking scheme

| Criterion | Marks | How we earn it |
|---|---|---|
| Depth and effort | 25 | Every deliverable complete, with real numbers and names |
| Original thinking | 20 | Own questions, own weights, honest failure analysis |
| Understanding of our products | 20 | Document, pitch and week-one plan tied to a named product |
| Communication | 20 | Clear README, confident video, readable in five minutes |
| Presentation and discipline | 15 | Clean folder, correct names, working public links, on time |
| Bonus | up to 10 | Something the company would actually use (Section 9) |

Below 60 is not shortlisted.

---

## 2. Design

```
PREPARE (once)
PDF -> text of each page -> 200-word passages with page numbers -> vectors -> index

ANSWER (each question)
question -> find best 4 passages -> local model answers from them only -> answer + pages
```

| Piece | Choice | Reason |
|---|---|---|
| Model runner | Ollama | One installer on Windows, Mac and Linux |
| Language model | `granite3.3:2b` | About 2B parameters, Apache 2.0, suits 8 GB RAM |
| Embedding model | `nomic-embed-text` | Small, open, runs locally |
| Keyword search | `rank-bm25` | Strong on exact terms such as course codes |
| Storage | NumPy file and JSON | One document does not need a database |
| Screen | Streamlit | Simple web page on the laptop |

**Other models:** `phi4-mini` (3.8B, MIT) if the laptop has 16 GB RAM. Check the parameter count and licence on the model page before using any other. Gemma 3 "4B" is slightly over the limit.

**First run and second run**

| | Run 1 (before) | Run 2 (after) |
|---|---|---|
| Search | Meaning only (`vector`) | Meaning plus keywords (`hybrid`) |
| Model, prompt, passage size, number of passages | Same | Same |

*Why this change:* meaning-based search can miss exact course codes and unit names. Keyword search is good at them. We expect hybrid to help, and we report the result even if it does not.

### Folder structure

```
offline-document-assistant/
├── README.md
├── NOTE.pdf                   one page note
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
├── rag.py                     prepare, search, answer
├── app.py                     the screen
├── evaluate.py                runs the 25 questions
├── summarise.py               makes the before and after table
├── score_universities.py      makes the ranking
├── questions.csv
├── university_evidence.csv
├── index.npy                  committed, so reviewers skip this step
├── chunks.json                committed
├── data/
│   └── syllabus.pdf
└── results/
    ├── run_vector.csv
    ├── run_hybrid.csv
    ├── evaluation.xlsx        submit
    ├── summary.md
    ├── failures.md
    └── universities.xlsx      submit
```

---

## 3. Work plan (one day, 28 December 2026)

The target is to submit by 20:00. If the deadline is earlier, shorten the university block first.

| Time | Work | Done when |
|---|---|---|
| 10:15 to 11:15 | Install, download the PDF, run the app | It answers with pages while Wi-Fi is off |
| 11:15 to 12:15 | Write the 25 questions and expected answers | `questions.csv` is full |
| 12:15 to 13:30 | Run both tests, mark, summarise, write failures | `summary.md` and `failures.md` are complete |
| 13:30 to 14:00 | Break. Create the public GitHub repository and push | The link opens in an incognito window |
| 14:00 to 17:00 | University evidence, ranking, top five | `universities.xlsx` is complete |
| 17:00 to 18:30 | Rehearse twice, record, upload the video | It is 3:00 or less and opens in an incognito window |
| 18:30 to 19:30 | README and one page note | No empty brackets remain |
| 19:30 to 20:00 | Fresh clone test, final checklist, submit | Submitted |

**Rules for today**

- Start the model downloads first, and study the company's site while they run.
- Push to GitHub after every block, so there is always something to submit.
- Keep the first model that works. Do not try several.
- Collect university evidence one feature at a time across all universities. It is faster than one university at a time.
- If the university work is behind at 16:00, reduce the longlist, but never below 25, and state how many were considered.
- Skip the bonus unless everything else is finished.

---

## 4. Part A: Build

### 4.1 Choose the PDF

- [ ] Public, with a link that can be shared
- [ ] At least 40 pages
- [ ] Text can be selected with the mouse. If not, it is a scan, so choose another
- [ ] Relevant to the company's product or customers

Use the AICTE model curriculum for B.Tech in AI and Data Science, which the assignment itself suggests. Download it from the AICTE website. If it is a scan or has under 40 pages, use a public university's B.Tech syllabus. **Do not write your own document:** the brief asks for a public one, and reviewers need to check answers against it. Save it as `data/syllabus.pdf`. If its terms do not allow sharing, leave it out of the repository and put the link in the README.

### 4.2 Set up

Install Python 3.10 or newer and Ollama (https://ollama.com), then:

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Mac / Linux:  source .venv/bin/activate
pip install -r requirements.txt
ollama pull granite3.3:2b
ollama pull nomic-embed-text
```

On Windows, use **Command Prompt**, not PowerShell, because PowerShell may block the `activate` script.

### 4.3 Files

**`requirements.txt`**

```text
ollama
pypdf
numpy
rank-bm25
streamlit
psutil
openpyxl
```

Once everything works, write the exact tested versions here (use `pip freeze` to see them).

**`.gitignore`**

```text
.venv/
__pycache__/
.DS_Store
```

**`.streamlit/config.toml`** (turns off Streamlit's usage statistics, which matters for an offline claim)

```toml
[browser]
gatherUsageStats = false
```

**`rag.py`**

```python
"""Prepare the document, search it, and answer from it. Runs locally."""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import ollama
from pypdf import PdfReader
from rank_bm25 import BM25Okapi

LLM = "granite3.3:2b"
EMBEDDER = "nomic-embed-text"
SIZE, OVERLAP = 200, 40          # words per passage, words shared with the next
TOP_K = 4                        # passages given to the model
REFUSAL = "Not found in the document."

HERE = Path(__file__).parent
INDEX, CHUNKS = HERE / "index.npy", HERE / "chunks.json"

PROMPT = """Answer the question using ONLY the passages below.
Cite the pages you used, like [p. 12].
If the answer is not in the passages, reply exactly: {refusal}

Passages:
{context}

Question: {question}"""


def embed(texts):
    vectors = np.array(ollama.embed(model=EMBEDDER, input=texts)["embeddings"])
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


def tokens(text):
    return re.findall(r"\w+", text.lower())


def split_page(words):
    start = 0
    while start < len(words):
        yield " ".join(words[start:start + SIZE])
        if start + SIZE >= len(words):
            break
        start += SIZE - OVERLAP


def build(pdf_path):
    pages = PdfReader(pdf_path).pages
    chunks = []
    for number, page in enumerate(pages, 1):
        words = (page.extract_text() or "").split()
        chunks += [{"page": number, "text": t} for t in split_page(words)]
    if not chunks:
        sys.exit("No text found. The PDF is probably a scan, so choose another.")
    vectors = []
    for i in range(0, len(chunks), 32):
        batch = ["search_document: " + c["text"] for c in chunks[i:i + 32]]
        vectors.append(embed(batch))
    np.save(INDEX, np.vstack(vectors))
    CHUNKS.write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")
    print(f"Indexed {len(pages)} pages as {len(chunks)} passages.")


def load():
    if not INDEX.exists() or not CHUNKS.exists():
        sys.exit("No index yet. Run: python rag.py data/syllabus.pdf")
    chunks = json.loads(CHUNKS.read_text(encoding="utf-8"))
    return chunks, np.load(INDEX), BM25Okapi([tokens(c["text"]) for c in chunks])


def search(question, db, mode="hybrid", k=TOP_K):
    """mode 'vector' = meaning only. 'hybrid' = meaning plus keywords."""
    if mode not in ("vector", "hybrid"):
        raise ValueError("mode must be 'vector' or 'hybrid'")
    chunks, vectors, bm25 = db
    rankings = [np.argsort(-(vectors @ embed(["search_query: " + question])[0]))]
    if mode == "hybrid":
        rankings.append(np.argsort(-bm25.get_scores(tokens(question))))
    score = np.zeros(len(chunks))
    for ranking in rankings:               # reciprocal rank fusion
        for position, index in enumerate(ranking):
            score[index] += 1 / (60 + position)
    return [chunks[i] for i in np.argsort(-score)[:k]]


def ask(question, db, mode="hybrid"):
    start = time.perf_counter()
    hits = search(question, db, mode)
    context = "\n\n".join(f"[p. {h['page']}] {h['text']}" for h in hits)
    prompt = PROMPT.format(refusal=REFUSAL, context=context, question=question)
    reply = ollama.chat(
        model=LLM,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "seed": 1, "num_ctx": 4096},
    )
    return {
        "answer": reply["message"]["content"].strip(),
        "hits": hits,
        "seconds": time.perf_counter() - start,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python rag.py data/syllabus.pdf")
    build(sys.argv[1])
```

**`app.py`**

```python
import streamlit as st

from rag import LLM, ask, load

st.set_page_config(page_title="Offline Document Assistant")
st.title("Offline Document Assistant")
st.caption(f"Runs on this laptop with {LLM}. Your question is not sent to the internet.")

db = st.cache_resource(load)()

with st.form("ask"):
    question = st.text_input("Ask a question about the document")
    submitted = st.form_submit_button("Ask")

if submitted and question.strip():
    with st.spinner("Reading the document..."):
        result = ask(question, db)
    st.write(result["answer"])
    st.caption(f"Answered in {result['seconds']:.1f} seconds")
    st.subheader("Passages searched")
    for hit in result["hits"]:
        with st.expander(f"Page {hit['page']}"):
            st.write(hit["text"])
```

### 4.4 Run it

```bash
python rag.py data/syllabus.pdf
streamlit run app.py
```

### 4.5 Done when

- [ ] A simple question gets a correct answer with the right page
- [ ] An unrelated question gets "Not found in the document."
- [ ] Both still work with Wi-Fi off
- [ ] The page number shown matches the PDF viewer (this can differ from the number printed on the page)

---

## 5. Part B: Measure

### 5.1 Write the 25 questions

Create `questions.csv` with this header, saved as UTF-8:

```csv
id,type,question,expected_answer,expected_page
```

| Column | What to write |
|---|---|
| `id` | 1 to 25 |
| `type` | `easy`, `hard` or `absent` |
| `expected_answer` | The correct answer, written **before** running the test |
| `expected_page` | PDF page. For several pages use `12;14`. Leave blank for `absent` |

- **Easy (10):** one fact in one place. *Pattern: "How many credits is [course]?"*
- **Hard (10):** compares two courses, combines pages, reads a table, or uses different words from the document.
- **Absent (5):** sounds reasonable but is not there. *Pattern: "What is the hostel fee?"* Search the PDF to confirm it is missing.

Do not change questions after seeing the results.

### 5.2 Run both tests

**`evaluate.py`**

```python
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
```

```bash
python evaluate.py vector
python evaluate.py hybrid
```

Use the same laptop, plugged in, with the same apps closed for both runs.

### 5.3 Mark by hand

Open each run file and fill in two columns with `1` or `0`:

| Column | `1` means |
|---|---|
| `correct` | Every part of the answer is right. For `absent`, it refused. Partly right is `0`, with a note |
| `made_up` | It states something the retrieved passages do not support |

An answer can be wrong without being made up, for example when it refuses a question the document does answer. Keep the file in CSV format when saving.

### 5.4 Make the table

**`summarise.py`**

```python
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
```

```bash
python summarise.py
```

**Be honest about size:** with 25 questions, one answer is worth 4 percentage points. A change of one or two answers may be chance, so say so.

### 5.5 Three worst failures

Put the most harmful first. A confident invention is worse than a refusal. Use this in `results/failures.md`:

```markdown
## Failure 1: [short name]
- **Question:**
- **Correct answer (page):**
- **What it said:**
- **Cause:** [see table]
- **What I would fix next:**
```

| What you see | Likely cause | Possible fix |
|---|---|---|
| Right page was not retrieved | Search | Better search, different passage size |
| Right page retrieved, wrong answer | Model | Stronger model, clearer prompt |
| Numbers mixed up from a table | PDF reading | A table-aware PDF reader |
| Only half of a two-part answer | Too few passages | Split the question, retrieve more |
| Invented an answer to an absent question | Weak refusal | Minimum match score before answering |

---

## 6. Part C: 25 private universities

### 6.1 Method

1. Decide the scope and state it. UGC lists **state private universities** separately from **deemed to be universities**, and some well-known private institutions are deemed. Including both is fine if you say so.
2. Make a longlist of 30 (reduced from 40 because the work is being done in one day).
3. Score all of them on the six features, then keep the best 25.
4. Record a link and date for every score.

**Names to consider for the longlist (not a ranking, and check each one's status):** BITS Pilani, VIT, SRM, Manipal, Amity, Lovely Professional, Chandigarh University, Shiv Nadar, Ashoka, Thapar, KIIT, Siksha 'O' Anusandhan, Symbiosis, UPES, Bennett, Sharda, Galgotias, Jain, Christ, PES, REVA, GITAM, KL, Nirma, Ahmedabad University, Pandit Deendayal Energy, Plaksha, Mahindra University, Woxsen, JK Lakshmipat, NMIMS, Amrita, Saveetha, Sathyabama, Kalasalingam.

### 6.2 Features

| Key | Feature | Weight | Why it matters | Where to look |
|---|---|---|---|---|
| `programmes` | AI and data science teaching | 20 | Ready users and faculty champions | University site, NIRF data |
| `sensitivity` | Sensitive data held | 20 | Strongest reason for on-device AI | University site: hospital, labs, research |
| `ability` | Ability to pay | 20 | A good fit without budget is not a customer | Spending in NIRF institution data |
| `momentum` | Recent AI activity | 15 | Shows they are buying now | Press releases and tenders, last 24 months |
| `scale` | Number of students | 15 | More value per deployment | NIRF data, university site |
| `quality` | Accreditation and rank | 10 | Stability and reference value | NAAC, NIRF |

These weights are a starting point. Change them to match the company's product, and explain why.

### 6.3 Scoring rules (0 to 5)

| Feature | 0 | 1 | 3 | 5 |
|---|---|---|---|---|
| `programmes` | None found | One elective or certificate | One full AI or data science degree | Several degrees plus a dedicated school or centre |
| `sensitivity` | None found | Student records only | Funded research or industry labs | Teaching hospital or medical college |
| `ability` | Not found | Lowest fifth of the longlist | Middle fifth | Highest fifth |
| `momentum` | None found | One general announcement | One named AI lab or partnership | Several, with at least one in the last 12 months |
| `scale` | Not found | Under 3,000 | 8,000 to 15,000 | Over 25,000 |
| `quality` | Not found | Accredited, lower grade | NAAC A or A+ | NAAC A++ or NIRF top 50 university |

Use 2 and 4 for cases in between. Not every university takes part in NIRF, so missing data may not mean a weak university. Say this in the sheet.

### 6.4 Evidence file

`university_evidence.csv` has one row per university per feature, so 30 universities make 180 rows:

```csv
university,state,type,feature,score,evidence,url,date_checked
```

- `type` is `state private` or `deemed`.
- `evidence` is the fact itself, such as the intake number, not an opinion.
- If nothing is found, use score `0` and evidence `not found`.

**`score_universities.py`**

```python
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
```

```bash
python score_universities.py
```

### 6.5 Explain the top five

For each one, write three sentences in the README or a sheet tab:

1. The two features that put it at the top, with the facts.
2. The biggest doubt about it.
3. The first use case to offer them.

Also report how steady the top five is. The script tests this by raising and lowering each weight by a quarter.

---

## 7. Part D: Three minute video

**Audience:** choose one, a Vice Chancellor or an enterprise CTO. The script below is for a Vice Chancellor. Rewrite it in your own words.

| Time | On screen | Message |
|---|---|---|
| 0:00 to 0:25 | Your face | "When staff paste student records into a public chatbot, that information leaves your campus. You may not even know it happened." |
| 0:25 to 0:40 | Turn Wi-Fi off | "This assistant runs on this laptop. I am switching off the internet." |
| 0:40 to 1:10 | Ask a real question, open the page | "It gives the answer and shows the page, so anyone can check it." |
| 1:10 to 1:30 | Ask an absent question | "When the answer is not there, it is designed to say so." |
| 1:30 to 2:10 | One simple picture | Data stays on campus. No fee per question. Works without internet. |
| 2:10 to 2:35 | Before and after table | "I tested it on 25 questions. It got [X] right and made something up [Y] times. Here is where it still fails." |
| 2:35 to 3:00 | Your face | "Give me one department and 30 days. We will measure the time saved together." |

**Words to replace**

| Do not say | Say |
|---|---|
| RAG, retrieval | It looks up the right page first |
| Embeddings, vectors | It searches by meaning |
| Hallucination | Making something up |
| Inference on the edge | It runs on your own computer |

**Claims to be careful with**

- India's Digital Personal Data Protection Act, 2023 is relevant. Check the current rules and dates on the government site first.
- Do not say on-device AI makes anyone "compliant" or "100% secure". It removes one risk, which is sending data to an outside AI service.
- Do not say it never makes things up. Give the measured rate.

**Recording checklist**

- [ ] 1080p, large text on screen, clear sound
- [ ] Model loaded before recording, so the first answer is not slow
- [ ] Wi-Fi icon visible when it is switched off
- [ ] Any cut in waiting time is labelled on screen
- [ ] 3:00 or less
- [ ] Link opens in an incognito window without signing in

---

## 8. Written documents

### 8.1 README template

````markdown
# Offline Document Assistant

Ask questions about [document] and get answers with page numbers.
It runs fully on your laptop. No paid API, no cloud model.

**Demo video (3 min):** [link]

| Measure | Before | After |
|---|---|---|
| [paste from results/summary.md] | | |

## Run it (under 10 minutes)

You need Python 3.10+, [Ollama](https://ollama.com), 8 GB RAM
and about 3 GB of free disk space.

```bash
git clone [repository link]
cd offline-document-assistant
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Mac / Linux:  source .venv/bin/activate
pip install -r requirements.txt
ollama pull granite3.3:2b
ollama pull nomic-embed-text
streamlit run app.py
```

Then open http://localhost:8501 and try:
- [an easy question that works]
- [a hard question that works]
- [an absent question it refuses]

The document is already indexed. To use another PDF:
`python rag.py path/to/file.pdf`

## Results
- [Evaluation sheet](results/evaluation.xlsx)
- [Three worst failures](results/failures.md)
- [University scoring sheet](results/universities.xlsx)

## How it works
[Four plain sentences]

## Limits
[What it gets wrong, the size of the test, the laptop it was tested on]

## Document and licences
[Document title, publisher, link. Model names and licences]
````

### 8.2 One page note (`NOTE.pdf`)

```markdown
# Note: [Your name]

**Tools used:** [Ollama, model names, Python libraries. Name every AI
assistant used and what it did]

**Time spent:** Build [ ] h | Measure [ ] h | Universities [ ] h |
Video [ ] h | Writing [ ] h | Total [ ] h

**What I would build in week one**
- Problem I noticed in [company product]: [ ]
- What I would build: [ ]
- Day 1-2: [ ]  Day 3-4: [ ]  Day 5: [ ]
- How we would know it worked: [one number]

**What I learned or got wrong:** [two honest sentences]
```

### 8.3 Fitting the company's products (20 marks)

Spend an hour on the company's website before writing the pitch, and answer:

1. What do they sell, and which product is closest to this assistant?
2. Who buys it: universities, companies or both?
3. What words do they use for their own product?
4. What can this project add that they do not show today?

Name the product in the video, the note and the reason for the university weights.

---

## 9. Bonus ideas (choose one)

- **One page pilot proposal** for the top-ranked university: use case, 30-day plan and success measure. *Recommended, because sales could use it.*
- **Hindi or regional language questions**, with their own small test.
- **Cost comparison** of on-device and paid API use for one campus, with every assumption shown.

Finish all required work first.

---

## 10. Final submission checklist

**Works**
- [ ] Fresh clone runs on a different laptop in under 10 minutes, timed
- [ ] Works with Wi-Fi off after setup
- [ ] Every answer shows its passages and pages

**Complete**
- [ ] GitHub repository is public, with a README
- [ ] `evaluation.xlsx` has all 25 questions, answers and scores for both runs
- [ ] `universities.xlsx` has 25 universities, with a source for every score
- [ ] Features and top five are explained
- [ ] Video is 3:00 or less
- [ ] `NOTE.pdf` is one page

**Honest**
- [ ] Numbers in the README, video and sheets match
- [ ] Failures and limits are stated
- [ ] AI assistance is listed in the note
- [ ] No `[FILL IN]` or empty brackets remain

**Tidy**
- [ ] No `.venv`, cache or stray files
- [ ] File names follow the company's instructions
- [ ] All links open in an incognito window
- [ ] Submitted before the deadline

---

## 11. Common problems

| Problem | Fix |
|---|---|
| Connection refused | Start the Ollama app, or run `ollama serve` |
| Model not found | Run both `ollama pull` commands again |
| Very slow answers | Close other apps, use a smaller model, or set `TOP_K = 3` before both runs |
| "No text found" | The PDF is a scan. Choose another |
| Page numbers look wrong | We count PDF pages, not printed numbers. Say so in the README |
| It refuses too often | Check whether the right page was retrieved. If so, the model is the weak point |
| Strange characters in Excel | Import the CSV as UTF-8 |
| `python` not found | Try `python3` on Mac or Linux, or `py` on Windows |

---

## 12. Prompt to use with an AI coding assistant

```text
Read PROJECT_BRIEF.md fully. Section 0 has the rules and my details.
Create the folder structure and code files from Sections 2, 4, 5 and 6.
Run each step and fix any errors, then show me the real output.
Do not write my 25 test questions, mark my answers, or invent any
number, source or university fact. Stop and ask me when you reach work
listed under "Work the candidate must do personally".
Start with Part A and stop when the checks in Section 4.5 pass.
```
