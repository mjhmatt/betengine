from fastapi import FastAPI
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

app = FastAPI(title="BetEngine")

# --- Pydantic Models ---

class Prediction(str, Enum):
    """Valid bet predictions."""
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    """What the client sends to place a bet."""
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000, description="Amount to wager")

class BetResponse(BaseModel):
    """What we send back after placing a bet."""
    id: int
    match_id: int
    prediction: Prediction
    stake: float
    odds: float
    potential_payout: float
    placed_at: str

class CreateTeamRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    league: str = Field(min_length=1, max_length=100)

class TeamResponse(BaseModel):
    id: int
    name: str
    league: str

# --- In-memory storage ---
bets_db = []
teams_db = [
    {"id": 1, "name": "Arsenal", "league": "Premier League"},
]
next_bet_id = 1
next_team_id = 2

# --- Endpoints ---

@app.post("/api/v1/bets", response_model=BetResponse, status_code=201)
def place_bet(bet: PlaceBetRequest):
    """Place a new bet. Try sending invalid data — FastAPI rejects it!"""
    global next_bet_id
    odds = 2.10  # Hardcoded for now

    new_bet = BetResponse(
        id=next_bet_id,
        match_id=bet.match_id,
        prediction=bet.prediction,
        stake=bet.stake,
        odds=odds,
        potential_payout=round(bet.stake * odds, 2),
        placed_at=datetime.now().isoformat(),
    )
    bets_db.append(new_bet.model_dump())
    next_bet_id += 1
    return new_bet

@app.get("/api/v1/bets")
def list_bets():
    return {"bets": bets_db, "count": len(bets_db)}

@app.post("/api/v1/teams", response_model=TeamResponse, status_code=201)
def create_team(team: CreateTeamRequest):
    global next_team_id
    new_team = {"id": next_team_id, "name": team.name, "league": team.league}
    teams_db.append(new_team)
    next_team_id += 1
    return new_team

# EXERCISE:
# 1. Try POST /api/v1/bets with {"match_id": 1, "prediction": "INVALID", "stake": 50}
#    → What error do you get?
# 2. Try POST /api/v1/bets with {"match_id": 1, "prediction": "HOME_WIN", "stake": -5}
#    → What happens?
# 3. Add a new model + endpoint: POST /api/v1/matches to create matches
