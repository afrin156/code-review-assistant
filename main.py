import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

import service

app = FastAPI(title="Code Review and Test Generation Assistant")
history = []


class Submission(BaseModel):
    code: str = Field(min_length=1, max_length=20000)


class GitHubFile(BaseModel):
    owner: str = Field(pattern=r"^[\w.-]+$")
    repo: str = Field(pattern=r"^[\w.-]+$")
    path: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/review")
def review(body: Submission):
    result = service.review(body.code)
    history.append({"type": "review"})
    return {"review": result}


@app.post("/generate-tests")
def generate_tests(body: Submission):
    tests = service.generate_tests(body.code)
    history.append({"type": "tests"})
    return {"tests": tests, "count": service.count_tests(tests)}


@app.post("/github/review")
def github_review(body: GitHubFile):
    try:
        code = service.fetch_github(body.owner, body.repo, body.path)
    except (httpx.HTTPError, KeyError, TypeError, ValueError):
        raise HTTPException(400, "Could not fetch that file from GitHub")
    result = service.review(code[:20000])
    history.append({"type": "github"})
    return {"review": result}


@app.get("/history")
def get_history():
    return {"total": len(history), "items": history}
