# Lesson 06 — Dependency Injection

## What's a Dependency?

Code that multiple endpoints need. Instead of copy-pasting, you inject it.

```python
from fastapi import Depends

def get_pagination(page: int = 1, per_page: int = 20):
    return {"page": page, "per_page": per_page, "offset": (page - 1) * per_page}

@app.get("/teams")
def list_teams(pagination = Depends(get_pagination)):
    # pagination.page, pagination.per_page available
    pass

@app.get("/matches")
def list_matches(pagination = Depends(get_pagination)):
    # Same pagination logic, zero duplication
    pass
```

Common dependencies you'll build:
- `get_db` — database session
- `get_current_user` — authenticated user
- `get_pagination` — page/limit params

This is THE pattern that makes FastAPI powerful. Module 04 and 05 use it heavily.
