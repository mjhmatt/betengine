# ============================================================
# SOLUTION: SQLAlchemy Models
# ============================================================
# These are the complete model definitions you'll use in the project.
# ============================================================

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship, DeclarativeBase
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    league = Column(String(100), nullable=False)
    founded = Column(Integer, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    def __repr__(self):
        return f"<Team {self.name}>"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    balance = Column(Float, default=1000.0)
    role = Column(String(20), default="user")
    created_at = Column(DateTime, server_default=func.now())

    bets = relationship("Bet", back_populates="user")

    def __repr__(self):
        return f"<User {self.username}>"


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    home_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    away_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    home_goals = Column(Integer, default=0)
    away_goals = Column(Integer, default=0)
    status = Column(String(20), default="upcoming")
    kickoff = Column(DateTime, nullable=False)

    home_team = relationship("Team", foreign_keys=[home_team_id])
    away_team = relationship("Team", foreign_keys=[away_team_id])
    bets = relationship("Bet", back_populates="match")

    def __repr__(self):
        return f"<Match {self.home_team_id} vs {self.away_team_id}>"


class Bet(Base):
    __tablename__ = "bets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    prediction = Column(String(20), nullable=False)
    stake = Column(Float, nullable=False)
    odds = Column(Float, nullable=False)
    potential_payout = Column(Float, nullable=False)
    status = Column(String(20), default="pending")
    placed_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="bets")
    match = relationship("Match", back_populates="bets")

    def __repr__(self):
        return f"<Bet {self.id}: {self.prediction} ${self.stake}>"


if __name__ == "__main__":
    print("Models defined successfully!")
    print(f"Tables: {[cls.__tablename__ for cls in [Team, User, Match, Bet]]}")
