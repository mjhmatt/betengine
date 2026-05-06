# ============================================================
# EXERCISE: Path & Query Parameters
# ============================================================
# Run:  cd 03-fastapi-basics/02-path-query-parameters && uvicorn exercise:app --reload
# Test: http://localhost:8000/docs
# ============================================================

from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI(title="BetEngine")

TEAMS = [
    {"id": 1, "name": "Arsenal", "league": "Premier League", "founded": 1886},
    {"id": 2, "name": "Chelsea", "league": "Premier League", "founded": 1905},
    {"id": 3, "name": "Barcelona", "league": "La Liga", "founded": 1899},
    {"id": 4, "name": "Real Madrid", "league": "La Liga", "founded": 1902},
    {"id": 5, "name": "Bayern Munich", "league": "Bundesliga", "founded": 1900},
    {"id": 6, "name": "Liverpool", "league": "Premier League", "founded": 1892},
]

MATCHES = [
    {"id": 1, "home_id": 1, "away_id": 2, "status": "finished", "home_goals": 3, "away_goals": 1},
    {"id": 2, "home_id": 3, "away_id": 4, "status": "live", "home_goals": 1, "away_goals": 1},
    {"id": 3, "home_id": 5, "away_id": 6, "status": "upcoming", "home_goals": 0, "away_goals": 0},
    {"id": 4, "home_id": 1, "away_id": 6, "status": "upcoming", "home_goals": 0, "away_goals": 0},
    {"id": 5, "home_id": 2, "away_id": 3, "status": "finished", "home_goals": 0, "away_goals": 2},
]

# TODO 1: GET /api/v1/teams — list all teams
# Add query parameters:
#   - league (optional str): filter by league
#   - limit (int, default 10, min 1, max 50): cap results
#   - sort_by (optional str): if "name", sort alphabetically
# Return: {"teams": [...], "count": N}

# YOUR CODE HERE:


# TODO 2: GET /api/v1/teams/{team_id} — get one team
# If not found, return {"error": "Team not found"} (we'll improve this later)
# Return the team dict

# YOUR CODE HERE:


# TODO 3: GET /api/v1/matches — list matches
# Add query parameters:
#   - status (optional str): filter by "upcoming", "live", "finished"
#   - team_id (optional int): show only matches involving this team (home OR away)
# Return: {"matches": [...], "count": N}

# YOUR CODE HERE:


# TODO 4: GET /api/v1/matches/{match_id} — get one match
# Include team names in the response by looking them up from TEAMS
# Return: {"id": 1, "home_team": "Arsenal", "away_team": "Chelsea", ...}

# YOUR CODE HERE:
