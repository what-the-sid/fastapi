import importlib

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.syspath_prepend("examples")
    return TestClient(importlib.import_module("main").app)


def test_get(client: TestClient):
    response = client.get("/pookkal")
    assert response.json() == {"thumba": 10, "chethi": 20, "jamanthi": 35}


def test_post(client: TestClient):
    response = client.post("/order", json={"poovu": "chethi", "ennam": 3})
    assert response.json() == {"poovu": "chethi", "vila": 60}


def test_unknown_flower(client: TestClient):
    response = client.post("/order", json={"poovu": "rosa", "ennam": 1})
    assert response.status_code == 404


def test_wrong_type(client: TestClient):
    response = client.post("/order", json={"poovu": "chethi", "ennam": "moonnu"})
    assert response.status_code == 422
