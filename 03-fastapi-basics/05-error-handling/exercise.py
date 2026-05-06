# ============================================================
# EXERCISE: Error Handling
# ============================================================
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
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

# TODO 1: Create a custom exception handler that formats ALL errors as:
# {"error": {"code": <status_code>, "message": <detail>}}

# YOUR CODE HERE:


# TODO 2: GET /api/v1/teams/{team_id}
# If team not found, raise HTTPException with 404 and a helpful message.

# YOUR CODE HERE:


# TODO 3: GET /api/v1/matches/{match_id}
# If match not found, raise 404.

# YOUR CODE HERE:


class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

# TODO 4: POST /api/v1/bets
# Validate that:
#   - The match_id exists (404 if not)
#   - The match status is "upcoming" (400 if not, message: "Cannot bet on a match that has already started")
# If valid, return the bet with status 201

# YOUR CODE HERE:
