# ============================================================
# LESSON 04 — Loops (solution.py)
# ============================================================

print("EXERCISE 1: League Table")
print("-" * 40)

standings = [
    ("Man City", 91), ("Arsenal", 89), ("Liverpool", 82),
    ("Aston Villa", 68), ("Spurs", 66), ("Newcastle", 60),
]

for i, (team, points) in enumerate(standings, start=1):
    print(f"{i}. {team} — {points} pts")

print()
print("EXERCISE 2: Bankroll Simulator")
print("-" * 40)

balance = 200.0
results = [False, True, False, False, True, True, False, True, False, False]
bet_size = 25.0
odds = 2.0

for i, won in enumerate(results, start=1):
    balance -= bet_size
    if won:
        balance += bet_size * odds
    status = "WIN" if won else "LOSS"
    print(f"Round {i}: {status} → Balance: ${balance:.2f}")

print(f"\nFinal balance: ${balance:.2f}")
print(f"{'Profit!' if balance > 200 else 'Loss!'}")

print()
print("EXERCISE 3: Comprehensions")
print("-" * 40)

matches = [
    {"home": "Arsenal",   "away": "Chelsea",  "hg": 3, "ag": 1},
    {"home": "Liverpool", "away": "Everton",  "hg": 0, "ag": 0},
    {"home": "Spurs",     "away": "West Ham", "hg": 1, "ag": 2},
    {"home": "Man City",  "away": "Brighton", "hg": 4, "ag": 0},
    {"home": "Newcastle", "away": "Wolves",   "hg": 2, "ag": 2},
]

draws = [m for m in matches if m["hg"] == m["ag"]]
print(f"Draws: {[(d['home'], d['away']) for d in draws]}")

total_goals = [m["hg"] + m["ag"] for m in matches]
print(f"Total goals: {total_goals}")

home_win_strings = [
    f"{m['home']} {m['hg']}-{m['ag']} {m['away']}"
    for m in matches if m["hg"] > m["ag"]
]
print(f"Home wins: {home_win_strings}")
