from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field
from enum import Enum

app = FastAPI(title="BetEngine")

TEAMS = {
    1: {"id": 1, "name": "Arsenal", "league": "Premier League"},
    2: {"id": 2, "name": "Chelsea", "league": "Premier League"},
}

MATCHES = {
    1: {"id": 1, "home_id": 1, "away_id": 2, "status": "finished"},
    2: {"id": 2, "home_id": 1, "away_id": 2, "status": "upcoming"},
}

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.status_code, "message": exc.detail}},
    )

@app.exception_handler(RequestValidationError)
async def validation_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"error": {"code": 422, "message": "Validation failed", "details": str(exc.errors())}},
    )

@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):
    team = TEAMS.get(team_id)
    if not team:
        raise HTTPException(status_code=404, detail=f"Team {team_id} not found")
    return team

@app.get("/api/v1/matches/{match_id}")
def get_match(match_id: int):
    match = MATCHES.get(match_id)
    if not match:
        raise HTTPException(status_code=404, detail=f"Match {match_id} not found")
    return match

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

bets_db = []

@app.post("/api/v1/bets", status_code=201)
def place_bet(bet: PlaceBetRequest):
    match = MATCHES.get(bet.match_id)
    if not match:
        raise HTTPException(status_code=404, detail=f"Match {bet.match_id} not found")
    if match["status"] != "upcoming":
        raise HTTPException(status_code=400, detail="Cannot bet on a match that has already started")
    new_bet = {"id": len(bets_db) + 1, **bet.model_dump(), "odds": 2.1}
    bets_db.append(new_bet)
    return new_bet
