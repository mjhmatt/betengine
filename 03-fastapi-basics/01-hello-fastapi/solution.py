from fastapi import FastAPI

app = FastAPI(title="BetEngine", version="0.1.0")

@app.get("/")
def root():
    return {"message": "Welcome to BetEngine API v1"}


@app.get("/health")
def health():
    return {"status": "healthy", "api": "BetEngine", "version": "0.1.0"}


@app.get("/api/v1/teams")
def list_teams():
    teams = [
        {"id": 1, "name": "Arsenal"},
        {"id": 2, "name": "Chelsea"},
        {"id": 3, "name": "Liverpool"},
        {"id": 4, "name": "Man City"},
        {"id": 5, "name": "Newcastle"},
    ]
    return {"teams": teams, "count": len(teams)}


@app.get("/api/v1/matches")
def list_matches():
    matches = [
        {"id": 1, "home_team": "Arsenal", "away_team": "Chelsea", "status": "finished"},
        {"id": 2, "home_team": "Liverpool", "away_team": "Man City", "status": "live"},
        {"id": 3, "home_team": "Spurs", "away_team": "West Ham", "status": "upcoming"},
    ]
    return {"matches": matches, "count": len(matches)}


@app.get("/about")
def about():
    return {"project": "BetEngine", "author": "Me", "description": "Football betting API"}
