# ============================================================
# LESSON: SQLAlchemy ORM Models
# ============================================================
# This file shows the models. To actually run against a DB,
# you need the full project (Module 08 docker-compose).
# For now, just read and understand the patterns.
# ============================================================

# pip install sqlalchemy asyncpg

# --- database.py (connection setup) ---
"""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql+asyncpg://betengine:secret123@localhost:5432/betengine"

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
"""

# --- What the models look like ---

print("SQLAlchemy Model Patterns")
print("=" * 50)

print("""
# models/team.py
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    league = Column(String(100), nullable=False)
    created_at = Column(DateTime, server_default=func.now())


# models/match.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    away_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    home_goals = Column(Integer, default=0)
    away_goals = Column(Integer, default=0)
    status = Column(String(20), default="upcoming")
    kickoff = Column(DateTime, nullable=False)

    # Relationships — access related objects directly
    home_team = relationship("Team", foreign_keys=[home_team_id])
    away_team = relationship("Team", foreign_keys=[away_team_id])


# models/user.py
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    balance = Column(Float, default=1000.0)
    role = Column(String(20), default="user")  # "user" or "admin"
    created_at = Column(DateTime, server_default=func.now())
""")

print()
print("Key concepts:")
print("  - Each class = one database table")
print("  - Column() defines a column with its type and constraints")
print("  - ForeignKey connects tables (like SQL REFERENCES)")
print("  - relationship() lets you access related objects in Python")
print("  - primary_key=True = the unique ID")
print("  - nullable=False = required field (NOT NULL)")
