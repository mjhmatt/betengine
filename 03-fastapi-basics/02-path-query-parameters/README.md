# Lesson 02 — Path & Query Parameters

## Path Parameters

Capture values from the URL:

```python
@app.get("/api/v1/teams/{team_id}")
def get_team(team_id: int):     # FastAPI converts to int automatically
    return {"id": team_id}
```

Visit `/api/v1/teams/5` → `team_id` is `5`.

FastAPI validates the type — `/api/v1/teams/abc` returns a 422 error automatically.

## Query Parameters

Optional filters after `?` in the URL:

```python
@app.get("/api/v1/matches")
def list_matches(status: str = None, limit: int = 10):
    # /matches?status=live&limit=5
    pass
```

- Parameters not in the path are automatically query params
- Default values make them optional
- Use `Query()` for additional validation

```python
from fastapi import Query

@app.get("/api/v1/matches")
def list_matches(
    status: str = Query(None, description="Filter by status"),
    limit: int = Query(10, ge=1, le=100, description="Max results"),
):
    pass
```
