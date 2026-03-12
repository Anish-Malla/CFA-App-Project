# CFA Level 1 Visual Finance Lab

This repository contains the foundation for a Streamlit-based visual finance lab organized around CFA Level I topic areas. The current milestone establishes the app shell, placeholder pages, reusable model engines, shared visualization helpers, and automated tests for the numerical layer.

## Local development

Create an environment and install the project:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run the app:

```bash
streamlit run app.py
```

Run tests:

```bash
pytest
```

## Project structure

- `app.py`: landing page and grouped sidebar navigation
- `pages/`: Streamlit pages for each lab topic
- `models/`: reusable finance and numerical engines
- `visualizations/`: Plotly chart helpers
- `utils/`: shared UI and formatting helpers
- `tests/`: model and smoke tests

## Deployment

### Docker

Build and run:

```bash
docker build -t cfa-visual-lab .
docker run --rm -p 8501:8501 cfa-visual-lab
```

### Streamlit Cloud

1. Push the repository to GitHub.
2. Create a new Streamlit Community Cloud app from [share.streamlit.io](https://share.streamlit.io/).
3. Select your repository, branch, and set the entrypoint to `app.py`.
4. Community Cloud will install dependencies from `requirements.txt`.
