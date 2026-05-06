# ============================================================
# LESSON: API Testing (learn.py)
# ============================================================
# This file demonstrates API testing patterns.
# Run with: pytest 07-testing/02-api-tests/learn.py -v
# ============================================================

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

# --- Mini app to test ---
app = FastAPI()

teams = [{"id": 1, "name": "Arsenal"}, {"id": 2, "name": "Chelsea"}]

@app.get("/api/v1/teams")
def list_teams():
    return {"teams": teams, "count": len(teams)}

@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):
    for t in teams:
        if t["id"] == team_id:
            return t
    raise HTTPException(404, "Team not found")

# --- Tests ---
client = TestClient(app)

def test_list_teams_returns_200():
    response = client.get("/api/v1/teams")
    assert response.status_code == 200

def test_list_teams_returns_teams():
    response = client.get("/api/v1/teams")
    data = response.json()
    assert "teams" in data
    assert data["count"] == 2

def test_get_team_found():
    response = client.get("/api/v1/teams/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Arsenal"

def test_get_team_not_found():
    response = client.get("/api/v1/teams/999")
    assert response.status_code == 404

def test_get_team_invalid_id():
    response = client.get("/api/v1/teams/abc")
    assert response.status_code == 422  # Validation error
