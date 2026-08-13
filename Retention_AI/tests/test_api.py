"""Smoke tests for the FastAPI backend — run with: pytest tests/"""
import sys
from pathlib import Path
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from app.main import app  # noqa: E402

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_list_customers_empty_db():
    res = client.get("/api/customers")
    assert res.status_code == 200
    assert isinstance(res.json(), list)


def test_create_intervention():
    payload = {"customer_id": "TEST-001", "action_type": "loyalty_call", "cost": 0}
    res = client.post("/api/interventions", json=payload)
    assert res.status_code == 201
    body = res.json()
    assert body["status"] == "pending"
    assert body["customer_id"] == "TEST-001"
