# Offline Document Assistant

Ask questions about the GGSIPU USICT B.Tech scheme and syllabi (43 pages) and get
answers with page numbers. It runs fully on your laptop. No paid API, no cloud model.

**Demo video (3 min):** [REPLACE WITH VIDEO LINK]

| Measure | Before | After |
|---|---|---|
| Accuracy, all | 20/25 (80%) | 23/25 (92%) |
| Accuracy, easy | 8/10 (80%) | 9/10 (90%) |
| Accuracy, hard | 7/10 (70%) | 9/10 (90%) |
| Correct refusals, absent | 5/5 (100%) | 5/5 (100%) |
| Made something up | 2/25 (8%) | 1/25 (4%) |
| Right page found | 6/20 (30%) | 9/20 (45%) |
| Average response time | 10.4 s | 9.7 s |
| Peak memory | 2.4 GB | 2.4 GB |

*Before = search by meaning only. After = meaning plus keywords. One change only:
hybrid search. Model, prompt, passage size and number of passages were identical.*

## Run it (under 10 minutes)

You need Python 3.10+, [Ollama](https://ollama.com), 8 GB RAM
and about 3 GB of free disk space.

```bash
git clone [REPLACE WITH REPOSITORY LINK]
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
- Easy: "What is the code for Engineering Mechanics?" → ICT-119 [p. 29]
- Hard: "What are the minimum credits for the B.Tech. degree?" → 160 [p. 13]
- Absent: "What is the tuition fee per semester for B.Tech. CSE?" → "Not found in the document."

The document is already indexed. To use another PDF:
`python rag.py path/to/file.pdf`

## Run it with Docker (no Python or Ollama install needed)

You need only [Docker](https://docs.docker.com/get-docker/) and about 4 GB of
free disk space (models are downloaded once into a volume).

```bash
git clone [REPLACE WITH REPOSITORY LINK]
cd offline-document-assistant
docker compose up -d
```

First run downloads the two models (~1.9 GB) and takes a few minutes; later
runs start in seconds. Open http://localhost:8501 and ask a question.

```bash
docker compose down        # stop
docker compose down -v     # stop and delete the downloaded models
```

Only port 8501 is exposed; Ollama stays inside the Docker network.

## Results
- [Evaluation sheet](results/evaluation.xlsx)
- [Before and after table](results/summary.md)
- [Three worst failures](results/failures.md)
- [University scoring sheet](results/universities.xlsx)

## How it works

The PDF is split into 200-word passages, each tagged with its page number.
Each passage is converted to numbers by a small local embedding model, and a
keyword index is built alongside it.
When you ask a question, the four best passages are found by meaning and by
keywords, then fused into one ranking.
A 2.5B local model answers using only those four passages and cites the pages,
or replies "Not found in the document." if they do not contain the answer.

## Limits

- Tested on 25 questions only. One answer is worth 4 percentage points, so the
  80% → 92% difference is three answers and could partly be chance.
- Tested on a Lenovo IdeaPad Pro 5 (Windows 11 Home, 32 GB RAM, no GPU), plugged in.
- The right page was retrieved for 30% (before) and 45% (after) of the questions
  that have an answer, even when the final answer was correct.
- Sometimes the model adds a short sentence after "Not found in the document."
  The refusal still comes first.
- Page numbers shown are PDF page numbers. In this document they match the
  printed "Page N of 42" numbers.

## Document and licences

- **Document:** *Scheme and Syllabi for Bachelor of Technology Programmes in
  CSE, IT, CSE–AI, CSE–DS and ECE*, University School of Information,
  Communication and Technology (USICT), Guru Gobind Singh Indraprastha University,
  academic session 2026-27, 43 pages.
  Public link: https://www.ipu.ac.in/usict/syllabus/sy1uscit270826.pdf
- **Models (both local, both open source):**
  `granite3.3:2b` — IBM, 2.5B parameters, Apache License 2.0;
  `nomic-embed-text` — Nomic AI, 137M parameters, Apache License 2.0.
  Run through [Ollama](https://ollama.com).
- **Python libraries:** pypdf, numpy, rank-bm25, streamlit, psutil, openpyxl.
