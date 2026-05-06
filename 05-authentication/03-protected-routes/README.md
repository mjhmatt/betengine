# Lesson 03 — Protected Routes

> **Time:** ~60 minutes

## The get_current_user Dependency

This is the core of your auth system. It:
1. Extracts the JWT from the `Authorization: Bearer <token>` header
2. Decodes and validates the token
3. Loads the user from the database
4. Returns the user object (or raises 401)

```python
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db = Depends(get_db),
):
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(401, "Invalid token")
    user = await db.get(User, int(payload["sub"]))
    if not user:
        raise HTTPException(401, "User not found")
    return user
```

## Using It

```python
@router.post("/api/v1/bets")
async def place_bet(
    bet: PlaceBetRequest,
    user = Depends(get_current_user),   # Guaranteed authenticated
    db = Depends(get_db),
):
    # user.id, user.balance, user.role all available
    pass
```

## Role-Based Access

```python
async def require_admin(user = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(403, "Admin access required")
    return user

@router.post("/api/v1/matches")
async def create_match(admin = Depends(require_admin)):
    pass  # Only admins reach here
```
