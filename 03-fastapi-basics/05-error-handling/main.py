from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

app = FastAPI(title="BetEngine")

TEAMS = {
    1: {"id": 1, "name": "Arsenal", "league": "Premier League"},
    2: {"id": 2, "name": "Chelsea", "league": "Premier League"},
}

# --- Custom error handler ---
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.status_code,
                "message": exc.detail,
            }
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": 422,
                "message": "Validation failed",
                "details": str(exc.errors()),
            }
        }
    )

# --- Endpoints with proper errors ---

@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):
    team = TEAMS.get(team_id)
    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Team with id {team_id} not found"
        )
    return team

# Try: /api/v1/teams/1 → 200 OK
# Try: /api/v1/teams/999 → 404 with our custom format
# Try: /api/v1/teams/abc → 422 validation error
