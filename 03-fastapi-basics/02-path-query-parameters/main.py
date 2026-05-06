from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI(title="BetEngine")

TEAMS = [
    {"id": 1, "name": "Arsenal", "league": "Premier League"},
    {"id": 2, "name": "Chelsea", "league": "Premier League"},
    {"id": 3, "name": "Barcelona", "league": "La Liga"},
    {"id": 4, "name": "Real Madrid", "league": "La Liga"},
]

MATCHES = [
    {"id": 1, "home": "Arsenal", "away": "Chelsea", "status": "finished", "score": "3-1"},
    {"id": 2, "home": "Barcelona", "away": "Real Madrid", "status": "upcoming", "score": None},
    {"id": 3, "home": "Arsenal", "away": "Liverpool", "status": "live", "score": "1-0"},
]


# PATH PARAMETER — /api/v1/teams/2
@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):
    for team in TEAMS:
        if team["id"] == team_id:
            return team
    return {"error": "Team not found"}  # We'll fix this in lesson 05


# QUERY PARAMETERS — /api/v1/matches?status=live&limit=5
@app.get("/api/v1/matches")
def list_matches(
    status: Optional[str] = Query(None, description="Filter: upcoming/live/finished"),
    league: Optional[str] = Query(None, description="Filter by league"),
    limit: int = Query(10, ge=1, le=100, description="Max results"),
):
    results = MATCHES

    if status:
        results = [m for m in results if m["status"] == status]

    return {"matches": results[:limit], "count": len(results[:limit])}


# EXERCISE: Add these endpoints:
# 1. GET /api/v1/teams — with optional ?league= filter
# 2. GET /api/v1/matches/{match_id} — return single match
# Run: cd 03-fastapi-basics/02-path-query-params && uvicorn main:app --reload
