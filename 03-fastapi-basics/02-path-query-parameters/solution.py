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

def find_team(team_id):
    for t in TEAMS:
        if t["id"] == team_id:
            return t
    return None


@app.get("/api/v1/teams")
def list_teams(
    league: Optional[str] = Query(None, description="Filter by league"),
    limit: int = Query(10, ge=1, le=50),
    sort_by: Optional[str] = Query(None, description="Sort by: name"),
):
    results = TEAMS
    if league:
        results = [t for t in results if t["league"].lower() == league.lower()]
    if sort_by == "name":
        results = sorted(results, key=lambda t: t["name"])
    results = results[:limit]
    return {"teams": results, "count": len(results)}


@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):
    team = find_team(team_id)
    if not team:
        return {"error": "Team not found"}
    return team


@app.get("/api/v1/matches")
def list_matches(
    status: Optional[str] = Query(None),
    team_id: Optional[int] = Query(None, description="Filter by team involvement"),
):
    results = MATCHES
    if status:
        results = [m for m in results if m["status"] == status]
    if team_id:
        results = [m for m in results if m["home_id"] == team_id or m["away_id"] == team_id]
    return {"matches": results, "count": len(results)}


@app.get("/api/v1/matches/{match_id}")
def get_match(match_id: int):
    for m in MATCHES:
        if m["id"] == match_id:
            home = find_team(m["home_id"])
            away = find_team(m["away_id"])
            return {
                "id": m["id"],
                "home_team": home["name"] if home else "Unknown",
                "away_team": away["name"] if away else "Unknown",
                "home_goals": m["home_goals"],
                "away_goals": m["away_goals"],
                "status": m["status"],
            }
    return {"error": "Match not found"}
