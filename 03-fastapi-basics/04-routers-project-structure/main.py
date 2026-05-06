# This lesson is about project structure. Look at the file layout:
#
# 03-fastapi-basics/04-routers/
# ├── main.py          ← This file (app entry point)
# ├── routers/
# │   ├── __init__.py
# │   ├── teams.py     ← Team endpoints
# │   ├── matches.py   ← Match endpoints
# │   └── bets.py      ← Bet endpoints
#
# Run: cd 03-fastapi-basics/04-routers && uvicorn main:app --reload

from fastapi import FastAPI

app = FastAPI(title="BetEngine API", version="0.2.0")

# In a real project, you'd import routers:
# from routers import teams, matches, bets
# app.include_router(teams.router)
# app.include_router(matches.router)
# app.include_router(bets.router)

# EXERCISE: Create the routers/ folder with teams.py, matches.py, bets.py
# Move the endpoints from previous lessons into the appropriate router files
# Import and include them in this main.py

@app.get("/")
def root():
    return {"message": "BetEngine API v0.2.0", "docs": "/docs"}

print("See README.md for how to structure your routers/")
print("This lesson is about creating files, not running a single script.")
