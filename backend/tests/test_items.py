import pytest
from fastapi.testclient import TestClient

from app.main import app



def test_items_create_and_list_ordering() -> None:
    with TestClient(app) as client:
        # initially empty
        resp = client.get("/items")
        assert resp.status_code == 200
        assert resp.json() == []

        # create two items
        r1 = client.post("/items", json={"text": "first"})
        assert r1.status_code == 201
        item1 = r1.json()
        assert {"id", "text", "created_at"}.issubset(item1.keys())
        assert isinstance(item1["created_at"], str)
        assert "T" in item1["created_at"]

        r2 = client.post("/items", json={"text": "second"})
        assert r2.status_code == 201
        item2 = r2.json()
        assert "T" in item2["created_at"]

        # list should return most recent first
        rlist = client.get("/items")
        assert rlist.status_code == 200
        data = rlist.json()
        assert [d["id"] for d in data] == [item2["id"], item1["id"]]



def test_items_reject_empty_text() -> None:
    with TestClient(app) as client:
        r = client.post("/items", json={"text": ""})
        assert r.status_code in (400, 422)


