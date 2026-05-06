# ============================================================
# LESSON: Alembic Migrations
# ============================================================
# This is a walkthrough — run each step in your terminal.
# ============================================================

print("Alembic Migration Walkthrough")
print("=" * 50)

steps = """
STEP 1: Install Alembic
  pip install alembic

STEP 2: Initialize (from your project root)
  alembic init alembic

STEP 3: Edit alembic.ini — set your database URL:
  sqlalchemy.url = postgresql://betengine:secret123@localhost:5432/betengine

STEP 4: Edit alembic/env.py — import your models:
  Add these lines near the top:

  from models import Base, Team, User, Match, Bet
  target_metadata = Base.metadata

  (Replace the existing target_metadata = None line)

STEP 5: Generate your first migration:
  alembic revision --autogenerate -m "create initial tables"

  This creates a file in alembic/versions/ with upgrade() and downgrade() functions.
  Open it and read it — it should have create_table for each model.

STEP 6: Apply the migration:
  alembic upgrade head

STEP 7: Verify in psql:
  docker exec -it betengine-db psql -U betengine
  \dt
  (Should show: teams, users, matches, bets, alembic_version)

STEP 8: Now try adding a field to a model and generating a new migration:
  - Add "logo_url = Column(String(500), nullable=True)" to Team
  - Run: alembic revision --autogenerate -m "add team logo url"
  - Run: alembic upgrade head
  - Check: \d teams (should show the new column)

STEP 9: Roll it back:
  alembic downgrade -1
  (The logo_url column disappears)
"""

print(steps)
