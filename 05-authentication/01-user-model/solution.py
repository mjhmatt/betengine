from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

# TODO 3
print("=== Password Hashing ===")
hashed1 = hash_password("arsenal_fan_99")
print(f"Hash 1: {hashed1}")

print(f"Correct password: {verify_password('arsenal_fan_99', hashed1)}")
print(f"Wrong password:   {verify_password('chelsea_fan_99', hashed1)}")

hashed2 = hash_password("arsenal_fan_99")
print(f"Hash 2: {hashed2}")
print(f"Same hash? {hashed1 == hashed2}")  # False — different salt

# TODO 4
print("\n=== Registration + Login ===")
stored_hash = hash_password("my_secret_password")
print("User registered!")

if verify_password("my_secret_password", stored_hash):
    print("Login attempt 1: Login successful!")
else:
    print("Login attempt 1: Invalid password!")

if verify_password("wrong_password", stored_hash):
    print("Login attempt 2: Login successful!")
else:
    print("Login attempt 2: Invalid password!")
