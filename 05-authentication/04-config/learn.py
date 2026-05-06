# ============================================================
# LESSON: Environment Variables & Config
# ============================================================
# pip install pydantic-settings python-dotenv
# ============================================================

print("=" * 50)
print("Environment Variables & Config")
print("=" * 50)

print("""
WHY: Never hardcode secrets in your code!
  - Database passwords
  - JWT secret keys
  - API keys
  - etc.

HOW: Use a .env file + pydantic-settings

STEP 1: Create a .env file in your project root:

  DATABASE_URL=postgresql+asyncpg://betengine:secret123@localhost:5432/betengine
  JWT_SECRET_KEY=super-secret-change-me-in-prod
  JWT_EXPIRE_MINUTES=30
  ENVIRONMENT=development

STEP 2: Create config.py:

  from pydantic_settings import BaseSettings

  class Settings(BaseSettings):
      database_url: str
      jwt_secret_key: str
      jwt_expire_minutes: int = 30
      environment: str = "development"

      class Config:
          env_file = ".env"

  settings = Settings()

STEP 3: Use it everywhere:

  from config import settings

  # In database.py:
  engine = create_async_engine(settings.database_url)

  # In security.py:
  token = jwt.encode(payload, settings.jwt_secret_key, algorithm="HS256")

  # In main.py:
  if settings.environment == "development":
      print("Running in dev mode")

RULES:
  1. .env goes in .gitignore (NEVER commit it)
  2. Provide a .env.example with placeholder values
  3. Use pydantic-settings for type validation
  4. Different .env per environment (dev, staging, prod)
""")
