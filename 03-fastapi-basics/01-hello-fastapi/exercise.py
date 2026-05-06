# ============================================================
# EXERCISE: Hello FastAPI
# ============================================================
# Start the server first:
#   cd 03-fastapi-basics/01-hello-fastapi
#   uvicorn main:app --reload
# Then open http://localhost:8000/docs to test your endpoints.
# ============================================================

from fastapi import FastAPI

app = FastAPI(title="BetEngine", version="0.1.0")

# DONE FOR YOU: root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to BetEngine API v1"}

# TODO 1: Create a GET /health endpoint that returns:
# {"status": "healthy", "api": "BetEngine", "version": "0.1.0"}

# YOUR CODE HERE:


# TODO 2: Create a GET /api/v1/teams endpoint that returns a list of
# 5 Premier League teams. Each team should be a dict with "id" (int)
# and "name" (str). Wrap the list in {"teams": [...], "count": 5}

# YOUR CODE HERE:


# TODO 3: Create a GET /api/v1/matches endpoint that returns 3 hardcoded
# matches. Each match should have: "id", "home_team", "away_team",
# "status" (one of: "upcoming", "live", "finished").
# Wrap in {"matches": [...], "count": 3}

# YOUR CODE HERE:


# TODO 4: Create a GET /about endpoint that returns:
# {"project": "BetEngine", "author": "<your name>", "description": "Football betting API"}

# YOUR CODE HERE:
