# ============================================================
# LESSON: Protected Routes (learn.py)
# ============================================================
# This is a complete FastAPI app with auth. Run it!
#   uvicorn learn:app --reload
# Then test in /docs:
#   1. POST /register → create a user
#   2. POST /login → get a token
#   3. Click "Authorize" button, paste the token
#   4. GET /me → see your user info
#   5. POST /bets → place a bet (requires auth)
# ============================================================

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta

app = FastAPI(title="BetEngine Auth Demo")

# --- Security setup ---
SECRET_KEY = "demo-secret-key"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# --- Fake database ---
users_db = {}
next_id = 1

# --- Models ---
class RegisterRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

# --- Auth helpers ---
def create_token(user_id: int, role: str):
    return jwt.encode(
        {"sub": str(user_id), "role": role, "exp": datetime.utcnow() + timedelta(hours=1)},
        SECRET_KEY, algorithm="HS256",
    )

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
        raise HTTPException(403, "Admin access required")
    return user

# --- Endpoints ---

@app.post("/register", status_code=201)
def register(body: RegisterRequest):
    global next_id
    for u in users_db.values():
        if u["username"] == body.username:
            raise HTTPException(400, "Username already taken")
    hashed = pwd_context.hash(body.password)
    user = {"id": next_id, "username": body.username, "hashed_password": hashed,
            "balance": 1000.0, "role": "user"}
    users_db[next_id] = user
    next_id += 1
    return {"id": user["id"], "username": user["username"]}

@app.post("/login")
def login(body: LoginRequest):
    for u in users_db.values():
        if u["username"] == body.username:
            if pwd_context.verify(body.password, u["hashed_password"]):
                token = create_token(u["id"], u["role"])
                return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(401, "Invalid credentials")

@app.get("/me")
def get_me(user=Depends(get_current_user)):
    return {"id": user["id"], "username": user["username"],
            "balance": user["balance"], "role": user["role"]}

@app.get("/admin-only")
def admin_endpoint(admin=Depends(require_admin)):
    return {"message": f"Hello admin {admin['username']}!"}
