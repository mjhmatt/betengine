# ============================================================
# LESSON: Password Hashing
# ============================================================
# pip install passlib[bcrypt]
# ============================================================

from passlib.context import CryptContext

# Create a password hasher using bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

print("=" * 50)
print("Password Hashing with bcrypt")
print("=" * 50)

password = "my_secure_password_123"

# Hash the password (one-way — can't reverse it)
hashed = pwd_context.hash(password)
print(f"Original:  {password}")
print(f"Hashed:    {hashed}")
print(f"Length:    {len(hashed)} characters")

# Hash again — different result! (random salt each time)
hashed2 = pwd_context.hash(password)
print(f"Hashed 2:  {hashed2}")
print(f"Same hash? {hashed == hashed2}")  # False!

print()
print("=" * 50)
print("Verifying Passwords")
print("=" * 50)

# Even though hashes differ, verify() works for both
print(f"Correct password:  {pwd_context.verify(password, hashed)}")     # True
print(f"Correct password:  {pwd_context.verify(password, hashed2)}")    # True
print(f"Wrong password:    {pwd_context.verify('wrong_pass', hashed)}") # False

print()
print("KEY RULES:")
print("  1. NEVER store plain passwords in a database")
print("  2. ALWAYS hash before storing")
print("  3. Use verify() to check — never compare hashes directly")
