# AI-Powered Code Review & Test Generation Assistant

REST API that reviews Python code, generates Pytest tests and reads files from GitHub.

**Tech:** Python, FastAPI, LangChain, Groq API, GitHub API, Pytest, Docker

## Endpoints
`GET /health`, `POST /review`, `POST /generate-tests`, `POST /github/review`, `GET /history`

## Run
```bash
pip install -r requirements.txt
cp .env.example .env        # add your Groq API key
uvicorn main:app --reload   # docs at /docs
pytest
python batch.py samples
```
Docker: `docker build -t code-review .` then `docker run -p 8000:8000 --env-file .env code-review`

`batch.py` executes the submitted code, so run it only on code you trust.
