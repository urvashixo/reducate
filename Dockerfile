FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY rag.py app.py evaluate.py summarise.py score_universities.py ./
COPY chunks.json index.npy ./
COPY data ./data
COPY .streamlit ./.streamlit

COPY docker_entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 8501

ENTRYPOINT ["/entrypoint.sh"]
