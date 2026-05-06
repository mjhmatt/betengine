# ============================================================
# EXERCISE: Routers
# ============================================================
# This exercise is about CODE ORGANISATION, not a single file.
#
# TODO: Create this folder structure:
#
# my_api/
# ├── main.py           ← App entry point (this is what uvicorn runs)
# ├── routers/
# │   ├── __init__.py   ← Empty file (makes it a Python package)
# │   ├── teams.py      ← All /teams endpoints
# │   ├── matches.py    ← All /matches endpoints
# │   └── bets.py       ← All /bets endpoints
#
# Step 1: Create the folder structure above
#
# Step 2: In routers/teams.py:
#   from fastapi import APIRouter
#   router = APIRouter(prefix="/api/v1/teams", tags=["Teams"])
#   @router.get("/")
#   def list_teams(): ...
#   @router.get("/{team_id}")
#   def get_team(team_id: int): ...
#   @router.post("/", status_code=201)
#   def create_team(...): ...
#
# Step 3: Do the same for matches.py and bets.py
#
# Step 4: In main.py:
#   from fastapi import FastAPI
#   from routers import teams, matches, bets
#   app = FastAPI(title="BetEngine")
#   app.include_router(teams.router)
#   app.include_router(matches.router)
#   app.include_router(bets.router)
#
# Step 5: Run it:
#   cd my_api && uvicorn main:app --reload
#
# Step 6: Visit http://localhost:8000/docs
#   You should see endpoints grouped by tag: Teams, Matches, Bets
# ============================================================

print("This exercise requires creating multiple files.")
print("Follow the steps in the comments above.")
print("The solution.py shows you what each file should contain.")
