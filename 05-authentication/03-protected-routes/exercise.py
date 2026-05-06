# ============================================================
# EXERCISE: Protected Routes
# ============================================================
# Extend the learn.py app with these features.
# ============================================================

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, Field
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
from enum import Enum

app = FastAPI(title="BetEngine Auth Exercise")

SECRET_KEY = "exercise-secret"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

users_db = {}
bets_db = []
next_user_id = 1
next_bet_id = 1

# --- Copy register, login, get_current_user from learn.py ---
# (You'll need them for the exercises below)

# YOUR AUTH CODE HERE:


class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

# TODO 1: POST /api/v1/bets — PROTECTED endpoint
# Requires authentication (Depends get_current_user)
# Check user has enough balance before accepting
# Deduct stake from balance
# Create bet and return it

# YOUR CODE HERE:


# TODO 2: GET /api/v1/bets/me — PROTECTED endpoint
# Return only the current user's bets (filter by user_id)

# YOUR CODE HERE:


# TODO 3: PATCH /api/v1/users/me/deposit — PROTECTED endpoint
# Accept {"amount": float} body (amount > 0, max 50000)
# Add amount to user's balance
# Return updated user

# YOUR CODE HERE:


# TODO 4: POST /api/v1/admin/create-match — ADMIN ONLY
# Requires admin role
# Accept match data and return it

# YOUR CODE HERE:
