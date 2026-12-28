#!/bin/sh
set -e

echo "Waiting for Ollama at $OLLAMA_HOST ..."
python - <<'PY'
import time
import ollama

for _ in range(90):
    try:
        ollama.list()
        break
    except Exception:
        time.sleep(2)
else:
    raise SystemExit("Ollama did not start in time")

have = {m["model"] for m in ollama.list()["models"]}
for name in ("granite3.3:2b", "nomic-embed-text"):
    if name not in have:
        print(f"Downloading {name} (first run only) ...")
        ollama.pull(name)
print("Models ready.")
PY

exec python -m streamlit run app.py --server.address 0.0.0.0 --server.headless true
