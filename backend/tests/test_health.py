# ====================================================================
# test_health.py - first automated tests.
# Run inside the container: docker compose exec api pytest -v
# ====================================================================

from fastapi.testclient import TestClient

from app.main import app

# TestClient calls the app directly in memory; no real server needed
client = TestClient(app)

def test_health_returns_ok():
    # The simplest possible test: endpoint exists and returns 200 + ok
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status" : "ok"}

def test_database_extensions_loaded():
    # Confirms the schema ran: pgvector and pg_trgm must be installed
    response = client.get("/health/db")
    assert response.status_code == 200
    extensions = response.json()["extensions"]
    assert "vector" in extensions
    assert "pg_trgm" in extensions

def test_games_are_seeded():
    # Confirms seed data exists; uses a set so order doesnt matter
    response = client.get("/games")
    assert response.status_code == 200
    codes = {game["code"] for game in response.json()}
    assert {"mtg", "pokemon"} <= codes