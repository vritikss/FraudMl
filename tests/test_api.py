
import pytest
from fastapi.testclient import TestClient
from types import SimpleNamespace

from api.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200


def test_invalid_feature_count():
    response = client.post(
        "/predict",
        json={"features": [0] * 29}
    )
    assert response.status_code == 400


def test_non_finite_input():
    response = client.post(
        "/predict",
        content='{"features": [Infinity' + ', 0' * 29 + ']}',
        headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 400


def test_valid_prediction(monkeypatch):
    class FakeDB:
        def add(self, record):
            self.record = record

        def commit(self):
            pass

        def refresh(self, record):
            record.id = 101

        def close(self):
            pass

    monkeypatch.setattr("api.main.SessionLocal", lambda: FakeDB())

    response = client.post(
        "/predict",
        json={"features": [0.0] * 30}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["transaction_id"] == 101
    assert data["prediction"] in ["Fraud", "Legitimate"]
    assert 0 <= data["fraud_probability"] <= 1
def test_transaction_history():
    response = client.get("/transactions")

    assert response.status_code == 200
    data = response.json()

    assert "total_transactions" in data
    assert "transactions" in data
