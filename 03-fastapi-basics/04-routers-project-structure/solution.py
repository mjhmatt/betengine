# ============================================================
# SOLUTION: What each file should contain
# ============================================================
# In a real project, these would be separate files.
# Below is the content for each one.
# ============================================================

print("""
=== routers/teams.py ===

from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/api/v1/teams", tags=["Teams"])

TEAMS = [
    {"id": 1, "name": "Arsenal", "league": "Premier League"},
    {"id": 2, "name": "Chelsea", "league": "Premier League"},
]

@router.get("/")
def list_teams(league: Optional[str] = None):
    results = TEAMS
    if league:
        results = [t for t in results if t["league"] == league]
    return {"teams": results, "count": len(results)}

@router.get("/{team_id}")
def get_team(team_id: int):
    for t in TEAMS:
        if t["id"] == team_id:
            return t
    return {"error": "Team not found"}


=== routers/bets.py ===

from fastapi import APIRouter
from pydantic import BaseModel, Field
from enum import Enum

router = APIRouter(prefix="/api/v1/bets", tags=["Bets"])

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

bets_db = []

@router.post("/", status_code=201)
def place_bet(bet: PlaceBetRequest):
    new_bet = {"id": len(bets_db) + 1, **bet.model_dump(), "odds": 2.1}
    bets_db.append(new_bet)
    return new_bet

@router.get("/")
def list_bets():
    return {"bets": bets_db}


=== main.py ===

from fastapi import FastAPI
from routers import teams, bets

app = FastAPI(title="BetEngine API", version="0.2.0")

app.include_router(teams.router)
app.include_router(bets.router)

@app.get("/")
def root():
    return {"message": "BetEngine API v0.2.0", "docs": "/docs"}
""")
