# Lesson 04 — Routers

## The Problem

Putting everything in one file gets messy. **APIRouter** lets you split
endpoints across multiple files.

## How Routers Work

```python
# routers/teams.py
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/teams", tags=["Teams"])

@router.get("/")
def list_teams():
    return {"teams": []}

# main.py
from fastapi import FastAPI
from routers import teams

app = FastAPI()
app.include_router(teams.router)
```

Each router is like a mini-app that gets plugged into the main app.
