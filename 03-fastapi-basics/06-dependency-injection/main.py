from fastapi import FastAPI, Depends, Query
from dataclasses import dataclass

app = FastAPI(title="BetEngine")

# --- Reusable dependency ---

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

# --- Sample data ---
ALL_TEAMS = [{"id": i, "name": f"Team {i}"} for i in range(1, 51)]
ALL_MATCHES = [{"id": i, "home": f"Team {i}", "away": f"Team {i+1}"} for i in range(1, 21)]

# --- Both endpoints reuse the same pagination ---

@app.get("/api/v1/teams")
def list_teams(pagination: PaginationParams = Depends(get_pagination)):
    subset = ALL_TEAMS[pagination.offset : pagination.offset + pagination.per_page]
    return {
        "teams": subset,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": len(ALL_TEAMS),
    }

@app.get("/api/v1/matches")
def list_matches(pagination: PaginationParams = Depends(get_pagination)):
    subset = ALL_MATCHES[pagination.offset : pagination.offset + pagination.per_page]
    return {
        "matches": subset,
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": len(ALL_MATCHES),
    }

# Try: /api/v1/teams?page=1&per_page=5
# Try: /api/v1/teams?page=3&per_page=10
# The pagination logic is written ONCE and used everywhere.
