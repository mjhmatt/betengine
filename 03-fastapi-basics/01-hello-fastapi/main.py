# ============================================================
# Your First FastAPI Application
# ============================================================
# Run:  uvicorn 03-fastapi-basics.01-hello-fastapi.main:app --reload
# Or:   cd 03-fastapi-basics/01-hello-fastapi && uvicorn main:app --reload
# Then: visit http://localhost:8000/docs
# ============================================================

from fastapi import FastAPI

# Create the app
app = FastAPI(
    title="BetEngine API",
    description="A football betting API — built from scratch!",
    version="0.1.0",
)

# Your first endpoint
@app.get("/")
def root():
    """The root endpoint — just a welcome message."""
    return {"message": "Welcome to BetEngine API v1"}


@app.get("/health")
def health():
    """Health check — confirms the API is running."""
    return {"status": "healthy", "version": "0.1.0"}


# A slightly more interesting endpoint
@app.get("/api/v1/teams")
def list_teams():
    """Return a hardcoded list of teams (we'll use a database later)."""
    teams = [
        {"id": 1, "name": "Arsenal", "league": "Premier League"},
        {"id": 2, "name": "Chelsea", "league": "Premier League"},
        {"id": 3, "name": "Liverpool", "league": "Premier League"},
    ]
    return {"teams": teams, "count": len(teams)}


# ============================================================
# 🏋️ EXERCISES:
# 1. Add a GET /api/v1/matches endpoint that returns 3 hardcoded matches
# 2. Add a GET /about endpoint that returns your name and the project name
# 3. Visit http://localhost:8000/docs and try each endpoint
# ============================================================
