from fastapi import FastAPI, Depends, Query, HTTPException
from dataclasses import dataclass
from typing import Optional

app = FastAPI(title="BetEngine")

ALL_TEAMS = [{"id": i, "name": f"Team {i}", "league": "Premier League"} for i in range(1, 51)]
ALL_BETS = [{"id": i, "user_id": (i % 3) + 1, "stake": i * 10, "status": "pending"} for i in range(1, 31)]

USERS = {
    1: {"id": 1, "username": "punter1", "balance": 1000.0},
    2: {"id": 2, "username": "punter2", "balance": 500.0},
    3: {"id": 3, "username": "highroller", "balance": 5000.0},
}

@dataclass
class PaginationParams:
    page: int = 1
    per_page: int = 20

    @property
    def offset(self):
        return (self.page - 1) * self.per_page

def get_pagination(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(20, ge=1, le=100, description="Items per page"),
) -> PaginationParams:
    return PaginationParams(page=page, per_page=per_page)

def get_current_user(user_id: Optional[int] = Query(None)):
    if user_id is None:
        raise HTTPException(status_code=401, detail="Not authenticated. Pass ?user_id=X")
    user = USERS.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user

@app.get("/api/v1/teams")
def list_teams(pagination: PaginationParams = Depends(get_pagination)):
    subset = ALL_TEAMS[pagination.offset : pagination.offset + pagination.per_page]
    return {
        "teams": subset,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": len(ALL_TEAMS),
    }

@app.get("/api/v1/bets")
def list_bets(
    pagination: PaginationParams = Depends(get_pagination),
    user_id: Optional[int] = Query(None, description="Filter by user"),
):
    results = ALL_BETS
    if user_id:
        results = [b for b in results if b["user_id"] == user_id]
    subset = results[pagination.offset : pagination.offset + pagination.per_page]
    return {
        "bets": subset,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": len(results),
    }

@app.get("/api/v1/users/me")
def get_me(user=Depends(get_current_user)):
    return user
