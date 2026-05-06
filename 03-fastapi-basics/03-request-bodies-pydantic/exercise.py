# ============================================================
# EXERCISE: Request Bodies & Pydantic
# ============================================================
from fastapi import FastAPI
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

app = FastAPI(title="BetEngine")

# --- Models (done for you) ---

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

# TODO 1: Create a CreateTeamRequest model with:
#   - name: str (min_length=2, max_length=100)
#   - league: str (min_length=2, max_length=100)
#   - founded: int (optional, ge=1800, le=2026)

# YOUR CODE HERE:


# TODO 2: Create a PlaceBetRequest model with:
#   - match_id: int
#   - prediction: Prediction (the enum above)
#   - stake: float (gt=0, le=10000)

# YOUR CODE HERE:


# TODO 3: Create a BetResponse model with:
#   - id: int
#   - match_id: int
#   - prediction: Prediction
#   - stake: float
#   - odds: float
#   - potential_payout: float
#   - placed_at: str

# YOUR CODE HERE:


# --- Storage ---
teams_db = []
bets_db = []
next_team_id = 1
next_bet_id = 1

# TODO 4: Create POST /api/v1/teams endpoint
# Accept a CreateTeamRequest body
# Return the created team with an auto-assigned id
# Use status_code=201

# YOUR CODE HERE:


# TODO 5: Create POST /api/v1/bets endpoint
# Accept a PlaceBetRequest body
# Assign odds=2.10 (hardcoded for now)
# Calculate potential_payout = stake * odds
# Return a BetResponse with status_code=201

# YOUR CODE HERE:


# TODO 6: Create GET /api/v1/bets endpoint
# Return all placed bets

# YOUR CODE HERE:
