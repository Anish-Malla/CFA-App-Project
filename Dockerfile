FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

WORKDIR /app

COPY pyproject.toml README.md ./
COPY app.py ./
COPY models ./models
COPY pages ./pages
COPY tests ./tests
COPY utils ./utils
COPY visualizations ./visualizations

RUN python -m pip install --upgrade pip && \
    python -m pip install .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
