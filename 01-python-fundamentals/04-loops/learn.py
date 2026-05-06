# ============================================================
# LESSON 04 — Loops & Comprehensions (learn.py)
# ============================================================

print("=" * 50)
print("PART 1: for Loops")
print("=" * 50)

teams = ["Arsenal", "Chelsea", "Liverpool", "Man City"]

for team in teams:
    print(f"  ⚽ {team}")

# With index using enumerate
print("\nLeague Table:")
for position, team in enumerate(teams, start=1):
    print(f"  {position}. {team}")

print()
print("=" * 50)
print("PART 2: Looping Through Dicts")
print("=" * 50)

match = {"home": "Arsenal", "away": "Chelsea", "score": "3-1", "status": "finished"}

for key, value in match.items():
    print(f"  {key}: {value}")

print()
print("=" * 50)
print("PART 3: range()")
print("=" * 50)

# Simulate matchdays
for matchday in range(1, 6):
    print(f"  Matchday {matchday}")

print()
print("=" * 50)
print("PART 4: while Loop")
print("=" * 50)

# Simulate a losing streak
balance = 100.0
bet_count = 0

while balance >= 20:
    balance -= 20    # Lose a bet
    bet_count += 1
    print(f"  Bet {bet_count}: Lost $20 → Balance: ${balance}")

print(f"  Broke after {bet_count} bets!")

print()
print("=" * 50)
print("PART 5: List Comprehensions")
print("=" * 50)

# Transform: get all team names in uppercase
upper = [t.upper() for t in teams]
print(f"Uppercase: {upper}")

# Filter: teams with name longer than 7 characters
long_names = [t for t in teams if len(t) > 7]
print(f"Long names: {long_names}")

# Real example: extract all home wins
matches = [
    {"home": "Arsenal",   "away": "Chelsea",  "hg": 3, "ag": 1},
    {"home": "Liverpool", "away": "Man City",  "hg": 1, "ag": 2},
    {"home": "Spurs",     "away": "West Ham",  "hg": 2, "ag": 0},
]

home_winners = [m["home"] for m in matches if m["hg"] > m["ag"]]
print(f"Home winners: {home_winners}")

# Dict comprehension: {team: payout}
bets = [
    {"team": "Arsenal", "stake": 50, "odds": 2.1, "won": True},
    {"team": "Liverpool", "stake": 30, "odds": 1.8, "won": False},
    {"team": "Spurs", "stake": 20, "odds": 3.0, "won": True},
]

payouts = {b["team"]: b["stake"] * b["odds"] for b in bets if b["won"]}
print(f"Payouts: {payouts}")

print()
print("✅ Done! Now try exercise.py")
