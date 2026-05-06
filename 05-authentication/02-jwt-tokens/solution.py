from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRET_KEY = "exercise-secret-key"
ALGORITHM = "HS256"

def create_access_token(user_id: int, role: str = "user") -> str:
    payload = {
        "sub": str(user_id),
        "role": role,
        "exp": datetime.utcnow() + timedelta(minutes=30),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None

# TODO 3
print("=== Create & Decode ===")
token = create_access_token(42, "user")
print(f"Token: {token[:50]}...")

payload = decode_access_token(token)
print(f"User ID: {payload['sub']}")
print(f"Role: {payload['role']}")

bad = decode_access_token("not.a.token")
print(f"Bad token: {bad}")  # None

# TODO 4
print("\n=== Expired Token ===")
expired_payload = {
    "sub": "42",
    "role": "user",
    "exp": datetime.utcnow() - timedelta(hours=1),
}
expired_token = jwt.encode(expired_payload, SECRET_KEY, algorithm=ALGORITHM)
result = decode_access_token(expired_token)
print(f"Expired token decoded: {result}")  # None
