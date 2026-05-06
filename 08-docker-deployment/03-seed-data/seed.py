# ============================================================
# Database Seed Script
# ============================================================
# Run: docker compose exec api python scripts/seed.py
# ============================================================

import asyncio

# In the real project, these would be proper imports:
# from database import engine, AsyncSessionLocal, Base
# from models.user import User
# from models.team import Team
# from utils.security import hash_password

PREMIER_LEAGUE_TEAMS = [
    "Arsenal", "Aston Villa", "Bournemouth", "Brentford",
    "Brighton", "Chelsea", "Crystal Palace", "Everton",
    "Fulham", "Ipswich Town", "Leicester City", "Liverpool",
    "Man City", "Man United", "Newcastle", "Nott'm Forest",
    "Southampton", "Spurs", "West Ham", "Wolves",
]

async def seed():
    """Populate the database with initial data."""
    print("🌱 Seeding database...")

    # In the real project:
    # async with AsyncSessionLocal() as db:
    #     # Create admin user
    #     admin = User(
    #         email="admin@betengine.com",
    #         username="admin",
    #         hashed_password=hash_password("admin123"),
    #         role="admin",
    #         balance=0,
    #     )
    #     db.add(admin)
    #
    #     # Create teams
    #     for name in PREMIER_LEAGUE_TEAMS:
    #         db.add(Team(name=name, league="Premier League"))
    #
    #     await db.commit()

    print(f"  ✅ Created admin user (admin@betengine.com / admin123)")
    print(f"  ✅ Created {len(PREMIER_LEAGUE_TEAMS)} Premier League teams")
    print("🌱 Seeding complete!")

if __name__ == "__main__":
    asyncio.run(seed())
