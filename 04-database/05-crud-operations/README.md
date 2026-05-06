# Lesson 05 — CRUD Operations with SQLAlchemy

> **Time:** ~60 minutes

## The Service Layer Pattern

Instead of putting database queries directly in your endpoints, you create
**service classes** that handle all database operations for each model.

```
Endpoint (router) → Service (business logic) → Database (SQLAlchemy)
```

This keeps your code organised and testable.

## The Four Operations

| Operation | SQL | SQLAlchemy | HTTP |
|-----------|-----|------------|------|
| **C**reate | INSERT | `db.add(obj)` | POST |
| **R**ead | SELECT | `db.execute(select(...))` | GET |
| **U**pdate | UPDATE | `obj.field = new_value` | PATCH/PUT |
| **D**elete | DELETE | `db.delete(obj)` | DELETE |

## Key Pattern: async with SQLAlchemy

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

async def get_team(db: AsyncSession, team_id: int):
    result = await db.execute(
        select(Team).where(Team.id == team_id)
    )
    return result.scalar_one_or_none()
```
