# ============================================================
# EXERCISE: Password Hashing
# ============================================================
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# TODO 1: Write a function hash_password(password: str) -> str
# that hashes a plain text password using pwd_context.hash()

# YOUR CODE HERE:


# TODO 2: Write a function verify_password(plain: str, hashed: str) -> bool
# that checks if a plain password matches a hash using pwd_context.verify()

# YOUR CODE HERE:


# TODO 3: Test your functions:
# - Hash "arsenal_fan_99"
# - Verify that "arsenal_fan_99" matches the hash (should be True)
# - Verify that "chelsea_fan_99" does NOT match (should be False)
# - Hash "arsenal_fan_99" AGAIN and show the hashes are different
#   (bcrypt uses random salt each time)

# YOUR CODE HERE:


# TODO 4: Simulate a user registration + login flow:
# - "Register": hash a password and store it in a variable called stored_hash
# - "Login attempt 1": verify correct password → should print "Login successful!"
# - "Login attempt 2": verify wrong password → should print "Invalid password!"

# YOUR CODE HERE:
