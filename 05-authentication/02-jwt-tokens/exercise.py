# ============================================================
# EXERCISE: JWT Tokens
# ============================================================
from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRET_KEY = "exercise-secret-key"
ALGORITHM = "HS256"

# TODO 1: Write a function create_access_token(user_id: int, role: str) -> str
# It should encode: {"sub": str(user_id), "role": role, "exp": now + 30 minutes}
# Return the JWT string

# YOUR CODE HERE:


# TODO 2: Write a function decode_access_token(token: str) -> dict
# It should decode the token and return the payload dict
# If the token is invalid or expired, return None (catch JWTError)

# YOUR CODE HERE:


# TODO 3: Test the full flow:
# - Create a token for user_id=42, role="user"
# - Decode it and print the user_id and role
# - Try decoding a garbage string "not.a.token" — should return None

# YOUR CODE HERE:


# TODO 4: Create an expired token (exp = now - 1 hour)
# Try to decode it — what happens?

# YOUR CODE HERE:
