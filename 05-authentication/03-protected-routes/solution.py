from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, Field
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
from enum import Enum

app = FastAPI(title="BetEngine Auth")

SECRET_KEY = "exercise-secret"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

users_db = {}
bets_db = []
next_user_id = 1
next_bet_id = 1

class RegisterRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

class Prediction(str, Enum):
    HOME_WIN = "HOME_WIN"
    AWAY_WIN = "AWAY_WIN"
    DRAW = "DRAW"

class PlaceBetRequest(BaseModel):
    match_id: int
    prediction: Prediction
    stake: float = Field(gt=0, le=10000)

class DepositRequest(BaseModel):
    amount: float = Field(gt=0, le=50000)

def create_token(user_id, role):
    return jwt.encode(
        {"sub": str(user_id), "role": role, "exp": datetime.utcnow() + timedelta(hours=1)},
        SECRET_KEY, algorithm="HS256")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = int(payload["sub"])
    except (JWTError, ValueError):
        raise HTTPException(401, "Invalid token")
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(401, "User not found")
    return user

def require_admin(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(403, "Admin only")
    return user

@app.post("/register", status_code=201)
def register(body: RegisterRequest):
    global next_user_id
    user = {"id": next_user_id, "username": body.username,
            "hashed_password": pwd_context.hash(body.password),
            "balance": 1000.0, "role": "user"}
    users_db[next_user_id] = user
    next_user_id += 1
    return {"id": user["id"], "username": user["username"]}

@app.post("/login")
def login(body: LoginRequest):
    for u in users_db.values():
        if u["username"] == body.username and pwd_context.verify(body.password, u["hashed_password"]):
            return {"access_token": create_token(u["id"], u["role"]), "token_type": "bearer"}
    raise HTTPException(401, "Invalid credentials")

# TODO 1
@app.post("/api/v1/bets", status_code=201)
def place_bet(bet: PlaceBetRequest, user=Depends(get_current_user)):
    global next_bet_id
    if user["balance"] < bet.stake:
        raise HTTPException(400, f"Insufficient balance: ${user['balance']}")
    user["balance"] -= bet.stake
    new_bet = {"id": next_bet_id, "user_id": user["id"], **bet.model_dump(),
               "odds": 2.1, "potential_payout": round(bet.stake * 2.1, 2), "status": "pending"}
    bets_db.append(new_bet)
    next_bet_id += 1
    return new_bet

# TODO 2
@app.get("/api/v1/bets/me")
def my_bets(user=Depends(get_current_user)):
    return {"bets": [b for b in bets_db if b["user_id"] == user["id"]]}

# TODO 3
@app.patch("/api/v1/users/me/deposit")
def deposit(body: DepositRequest, user=Depends(get_current_user)):
    user["balance"] += body.amount
    return {"username": user["username"], "balance": user["balance"]}

# TODO 4
@app.post("/api/v1/admin/create-match", status_code=201)
def create_match(admin=Depends(require_admin)):
    return {"message": "Match created (placeholder)"}
