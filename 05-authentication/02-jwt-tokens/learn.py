# ============================================================
# LESSON: JWT Tokens
# ============================================================
# pip install python-jose[cryptography]
# ============================================================

from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "my-super-secret-key-change-in-production"
ALGORITHM = "HS256"

print("=" * 50)
print("Creating a JWT Token")
print("=" * 50)

# The payload — data we want to encode in the token
payload = {
    "sub": "42",               # Subject: user ID
    "role": "user",            # User's role
    "exp": datetime.utcnow() + timedelta(minutes=30),  # Expires in 30min
}

# Create the token
token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
print(f"Token: {token}")
print(f"Length: {len(token)} characters")

# A JWT has 3 parts separated by dots:
parts = token.split(".")
print(f"Parts: {len(parts)} (header.payload.signature)")

print()
print("=" * 50)
print("Decoding a JWT Token")
print("=" * 50)

# Decode and verify
decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
print(f"Decoded: {decoded}")
print(f"User ID: {decoded['sub']}")
print(f"Role: {decoded['role']}")

print()
print("=" * 50)
print("What Happens with a Bad Token?")
print("=" * 50)

from jose import JWTError

# Wrong secret key
try:
    jwt.decode(token, "wrong-key", algorithms=[ALGORITHM])
except JWTError as e:
    print(f"Wrong key: {e}")

# Tampered token
try:
    jwt.decode(token + "tampered", SECRET_KEY, algorithms=[ALGORITHM])
except JWTError as e:
    print(f"Tampered: {e}")

print()
print("HOW AUTH WORKS:")
print("  1. User logs in with email + password")
print("  2. Server verifies password, creates JWT with user ID inside")
print("  3. Server sends JWT back to client")
print("  4. Client includes JWT in every request: Authorization: Bearer <token>")
print("  5. Server decodes JWT to know who's making the request")
