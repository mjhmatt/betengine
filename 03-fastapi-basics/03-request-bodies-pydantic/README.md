# Lesson 03 — Request Bodies & Pydantic Models

## The Problem

When a client sends data (POST/PUT/PATCH), you need to:
1. Parse the JSON body
2. Validate the data (is the stake positive? is the prediction valid?)
3. Convert it to Python objects

**Pydantic** does all three automatically.

## Pydantic BaseModel

```python
from pydantic import BaseModel, Field

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: str
    stake: float = Field(gt=0, le=10000)
```

Use it in an endpoint:

```python
@app.post("/api/v1/bets", status_code=201)
def place_bet(bet: PlaceBetRequest):
    # bet.match_id, bet.prediction, bet.stake
    # Already validated! Invalid data = automatic 422 error
    return {"message": "Bet placed", "data": bet.model_dump()}
```

## Field Validation

```python
class PlaceBetRequest(BaseModel):
    match_id: int                                        # Required int
    prediction: str                                      # Required string
    stake: float = Field(gt=0, le=10000)                # 0 < stake <= 10000
    
class CreateTeamRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)     # Length limits
    league: str
```

## Response Models

Control what the API sends back:

```python
class BetResponse(BaseModel):
    id: int
    stake: float
    odds: float
    potential_payout: float

@app.post("/api/v1/bets", response_model=BetResponse, status_code=201)
def place_bet(bet: PlaceBetRequest):
    ...
```
