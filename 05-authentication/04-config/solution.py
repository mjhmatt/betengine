# ============================================================
# SOLUTION: config.py
# ============================================================

print("""
# --- .env ---
DATABASE_URL=postgresql+asyncpg://betengine:secret123@localhost:5432/betengine
JWT_SECRET_KEY=my-dev-secret-key-12345
JWT_EXPIRE_MINUTES=60
ENVIRONMENT=development
MAX_BET_AMOUNT=10000
DEFAULT_BALANCE=1000.0

# --- .env.example ---
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
JWT_SECRET_KEY=change-me
JWT_EXPIRE_MINUTES=30
ENVIRONMENT=development
MAX_BET_AMOUNT=10000
DEFAULT_BALANCE=1000.0

# --- config.py ---
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    jwt_secret_key: str
    jwt_expire_minutes: int = 30
    environment: str = "development"
    max_bet_amount: float = 10000.0
    default_balance: float = 1000.0

    class Config:
        env_file = ".env"

settings = Settings()

# --- Usage ---
from config import settings

print(f"Running in {settings.environment} mode")
print(f"DB: {settings.database_url}")
print(f"JWT expires in {settings.jwt_expire_minutes} minutes")
print(f"Max bet: ${settings.max_bet_amount}")
""")
