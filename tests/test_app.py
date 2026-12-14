from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_home():
    assert client.get("/").status_code == 200


def test_blank_message():
    assert client.post("/chat", json={"mensaje": "   "}).status_code == 422


def test_long_message():
    assert client.post("/chat", json={"mensaje": "x" * 4001}).status_code == 422


def test_missing_key(monkeypatch):
    monkeypatch.delenv("NVIDIA_API_KEY", raising=False)
    assert client.post("/chat", json={"mensaje": "Planificar"}).status_code == 503


def test_invalid_role():
    assert client.post("/chat", json={"mensaje": "Planificar", "historial": [{"role": "system", "content": "test"}]}).status_code == 422
