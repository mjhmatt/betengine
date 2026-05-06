from fastapi import FastAPI
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
from typing import Optional

app = FastAPI(title="BetEngine")

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class CreateTeamRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    league: str = Field(min_length=2, max_length=100)
    founded: Optional[int] = Field(None, ge=1800, le=2026)

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

class BetResponse(BaseModel):
    id: int
    match_id: int
    prediction: Prediction
    stake: float
    odds: float
    potential_payout: float
    placed_at: str

teams_db = []
bets_db = []
next_team_id = 1
next_bet_id = 1

@app.post("/api/v1/teams", status_code=201)
def create_team(team: CreateTeamRequest):
    global next_team_id
    new_team = {"id": next_team_id, **team.model_dump()}
    teams_db.append(new_team)
    next_team_id += 1
    return new_team

@app.get("/api/v1/teams")
def list_teams():
    return {"teams": teams_db, "count": len(teams_db)}

@app.post("/api/v1/bets", response_model=BetResponse, status_code=201)
def place_bet(bet: PlaceBetRequest):
    global next_bet_id
    odds = 2.10
    response = BetResponse(
        id=next_bet_id,
        match_id=bet.match_id,
        prediction=bet.prediction,
        stake=bet.stake,
        odds=odds,
        potential_payout=round(bet.stake * odds, 2),
        placed_at=datetime.now().isoformat(),
    )
    bets_db.append(response.model_dump())
    next_bet_id += 1
    return response

@app.get("/api/v1/bets")
def list_bets():
    return {"bets": bets_db, "count": len(bets_db)}
