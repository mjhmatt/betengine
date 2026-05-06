# ============================================================
# EXERCISE: Write API Tests
# ============================================================
import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from enum import Enum

# --- App to test ---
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

# TODO 1: Test that POST /api/v1/bets with valid data returns 201

# YOUR TEST HERE:


# TODO 2: Test that the returned bet has correct fields (id, stake, odds, payout, status)

# YOUR TEST HERE:


# TODO 3: Test that invalid prediction returns 422

# YOUR TEST HERE:


# TODO 4: Test that negative stake returns 422

# YOUR TEST HERE:


# TODO 5: Test that GET /api/v1/bets returns all placed bets

# YOUR TEST HERE:


# TODO 6: Test the full flow: place 3 bets, then list them, assert count == 3

# YOUR TEST HERE:
