from fastapi.testclient import TestClient

import service
from main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_review(monkeypatch):
    monkeypatch.setattr(service, "ask_llm", lambda s, u: "Looks fine")
    assert client.post("/review", json={"code": "x = 1"}).json()["review"] == "Looks fine"


def test_generate_and_run(monkeypatch):
    reply = "```python\nfrom submission import add\n\ndef test_add():\n    assert add(1, 2) == 3\n```"
    monkeypatch.setattr(service, "ask_llm", lambda s, u: reply)
    code = "def add(a, b):\n    return a + b\n"
    body = client.post("/generate-tests", json={"code": code}).json()
    assert body["count"] == 1
    assert service.run_tests(code, body["tests"])["passed"]


def test_empty_code_rejected():
    assert client.post("/review", json={"code": ""}).status_code == 422
