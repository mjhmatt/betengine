# ============================================================
# EXERCISE: SQL Essentials
# ============================================================
# Run these SQL commands in psql:
#   docker exec -it betengine-db psql -U betengine
#
# After completing the SQL exercises, run this file to verify.
# ============================================================

print("SQL Exercises — run these in psql")
print("=" * 50)
print()

exercises = [
    ("1. Create the tables",
     "Run the CREATE TABLE statements from learn.sql"),

    ("2. Insert data",
     "Run the INSERT statements from learn.sql"),

    ("3. Write a query: Find all Premier League teams",
     "SELECT * FROM teams WHERE league = 'Premier League';"),

    ("4. Write a query: Count total bets",
     "SELECT COUNT(*) FROM bets;"),

    ("5. Write a query: Total amount staked per user",
     "SELECT user_name, SUM(stake) as total FROM bets GROUP BY user_name;"),

    ("6. Write a JOIN: Get matches with team names",
     """SELECT m.id, t1.name AS home, t2.name AS away, m.status
FROM matches m
JOIN teams t1 ON m.home_team_id = t1.id
JOIN teams t2 ON m.away_team_id = t2.id;"""),

    ("7. CHALLENGE: Find all bets on matches where home team won",
     """SELECT b.*, t1.name AS home, t2.name AS away
FROM bets b
JOIN matches m ON b.match_id = m.id
JOIN teams t1 ON m.home_team_id = t1.id
JOIN teams t2 ON m.away_team_id = t2.id
WHERE m.home_goals > m.away_goals;"""),

    ("8. CHALLENGE: Find users who have bet more than $40 total",
     """SELECT user_name, SUM(stake) as total_staked
FROM bets
GROUP BY user_name
HAVING SUM(stake) > 40;"""),
]

for num, (title, sql) in enumerate(exercises):
    print(f"\n{title}")
    print(f"  Try writing the query yourself first!")
    print(f"  Solution: {sql}")

print("\n\nOnce comfortable with these queries, move to lesson 03: SQLAlchemy!")
