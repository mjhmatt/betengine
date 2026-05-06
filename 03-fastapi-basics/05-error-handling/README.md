# Lesson 05 — Error Handling in FastAPI

## HTTPException

Instead of returning `{"error": "..."}`, raise proper HTTP errors:

```python
from fastapi import HTTPException

@app.get("/teams/{team_id}")
def get_team(team_id: int):
    team = find_team(team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team
```

The client gets a 404 status code with `{"detail": "Team not found"}`.

## Custom Exception Handlers

Standardise all error responses:

```python
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"code": exc.status_code, "message": exc.detail}}
    )
```
