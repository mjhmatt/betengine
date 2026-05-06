# Lesson 02 — Testing FastAPI Endpoints

## Integration Tests

Unit tests check individual functions. Integration tests check the whole flow:
HTTP request → route → logic → response.

## httpx + pytest

```python
import pytest
from httpx import AsyncClient, ASGITransport
from main import app

@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

@pytest.mark.asyncio
async def test_list_teams(client):
    response = await client.get("/api/v1/teams")
    assert response.status_code == 200
    data = response.json()
    assert "teams" in data
```

## Testing Auth Flows

```python
@pytest.fixture
async def auth_headers(client):
    await client.post("/register", json={"username": "test", "password": "pass123"})
    resp = await client.post("/login", json={"username": "test", "password": "pass123"})
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.mark.asyncio
async def test_place_bet_requires_auth(client):
    resp = await client.post("/api/v1/bets", json={"match_id": 1, "stake": 50})
    assert resp.status_code == 401
```
