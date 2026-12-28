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
