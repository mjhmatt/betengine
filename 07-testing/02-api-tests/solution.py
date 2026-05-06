import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from enum import Enum

app = FastAPI()
bets_db = []

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

@app.post("/api/v1/bets", status_code=201)
def place_bet(bet: PlaceBetRequest):
    new_bet = {"id": len(bets_db) + 1, **bet.model_dump(), "odds": 2.1,
               "payout": round(bet.stake * 2.1, 2), "status": "pending"}
    bets_db.append(new_bet)
    return new_bet

@app.get("/api/v1/bets")
def list_bets():
    return {"bets": bets_db, "count": len(bets_db)}

client = TestClient(app)

def test_place_bet_returns_201():
    resp = client.post("/api/v1/bets", json={"match_id": 1, "prediction": "HOME_WIN", "stake": 50})
    assert resp.status_code == 201

def test_place_bet_returns_correct_fields():
    resp = client.post("/api/v1/bets", json={"match_id": 1, "prediction": "DRAW", "stake": 30})
    data = resp.json()
    assert "id" in data
    assert data["stake"] == 30
    assert data["odds"] == 2.1
    assert data["payout"] == 63.0
    assert data["status"] == "pending"

def test_invalid_prediction_returns_422():
    resp = client.post("/api/v1/bets", json={"match_id": 1, "prediction": "MAYBE", "stake": 50})
    assert resp.status_code == 422

def test_negative_stake_returns_422():
    resp = client.post("/api/v1/bets", json={"match_id": 1, "prediction": "HOME_WIN", "stake": -5})
    assert resp.status_code == 422

def test_list_bets():
    resp = client.get("/api/v1/bets")
    assert resp.status_code == 200
    assert "bets" in resp.json()

def test_full_flow():
    bets_db.clear()
    for pred in ["HOME_WIN", "DRAW", "AWAY_WIN"]:
        client.post("/api/v1/bets", json={"match_id": 1, "prediction": pred, "stake": 25})
    resp = client.get("/api/v1/bets")
    assert resp.json()["count"] == 3
