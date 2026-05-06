# ============================================================
# EXERCISE: Dependency Injection
# ============================================================
from fastapi import FastAPI, Depends, Query, HTTPException
from dataclasses import dataclass

app = FastAPI(title="BetEngine")

# --- Sample data ---
ALL_TEAMS = [{"id": i, "name": f"Team {i}", "league": "Premier League"} for i in range(1, 51)]
ALL_BETS = [{"id": i, "user_id": (i % 3) + 1, "stake": i * 10, "status": "pending"} for i in range(1, 31)]

# TODO 1: Create a PaginationParams dependency
# It should accept query params: page (int, default 1, min 1) and
# per_page (int, default 20, min 1, max 100)
# It should have an 'offset' property: (page - 1) * per_page

# YOUR CODE HERE:


# TODO 2: Create a get_pagination function that returns PaginationParams
# and can be used with Depends()

# YOUR CODE HERE:


# TODO 3: Use the pagination dependency in GET /api/v1/teams
# Slice ALL_TEAMS using offset and per_page
# Return: {"teams": [...], "page": N, "per_page": N, "total": 50}

# YOUR CODE HERE:


# TODO 4: Use the SAME pagination dependency in GET /api/v1/bets
# Also add a user_id query parameter (optional int) to filter by user
# Return: {"bets": [...], "page": N, "per_page": N, "total": N}

# YOUR CODE HERE:


# BONUS TODO 5: Create a "fake auth" dependency called get_current_user
# that reads a query param ?user_id=X and returns a dict with user info.
# If no user_id provided, raise HTTPException(401, "Not authenticated").
# Use it in a GET /api/v1/users/me endpoint.

# YOUR CODE HERE:
