import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).parents[1]))
from app import app  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("EXPENSES_DB", str(tmp_path / "test.db"))
    return TestClient(app)


def add(client, **overrides):
    body = {"spent_on": "2026-01-02", "note": "Kopi", "amount": 25000, **overrides}
    return client.post("/api/expenses", json=body)


def test_add_and_list(client):
    assert add(client).status_code == 201
    assert [row["note"] for row in client.get("/api/expenses").json()] == ["Kopi"]


def test_reject_non_positive_amount(client):
    assert add(client, amount=0).status_code == 422


def test_delete(client):
    expense_id = add(client).json()["id"]
    assert client.delete(f"/api/expenses/{expense_id}").status_code == 204
    assert client.get("/api/expenses").json() == []
    assert client.delete(f"/api/expenses/{expense_id}").status_code == 404
