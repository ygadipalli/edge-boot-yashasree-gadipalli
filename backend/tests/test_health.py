import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from app.main import app as fastapi_app


def test_healthz():
    with TestClient(fastapi_app) as client:
        resp = client.get("/healthz")
        assert resp.status_code == 200
        assert resp.json() == {"status": "ok"}


