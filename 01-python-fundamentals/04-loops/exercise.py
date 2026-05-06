# ============================================================
# LESSON 04 — Loops (exercise.py)
# ============================================================

print("EXERCISE 1: Print a League Table")
print("-" * 40)

# TODO: Given this list of (team, points) tuples, print a numbered table:
# "1. Man City — 91 pts"
# "2. Arsenal — 89 pts"
# etc.
# Hint: use enumerate with start=1

standings = [
    ("Man City", 91), ("Arsenal", 89), ("Liverpool", 82),
    ("Aston Villa", 68), ("Spurs", 66), ("Newcastle", 60),
]

# YOUR CODE HERE:


print()
print("EXERCISE 2: Betting Bankroll Simulator")
print("-" * 40)

# TODO: Start with balance = 200.0
# Each round, deduct a $25 bet.
# Use this list of results (True = win at 2.0 odds, False = loss):
results = [False, True, False, False, True, True, False, True, False, False]

# Loop through results. For each:
#   - Deduct $25
#   - If won: add back $25 * 2.0
#   - Print: "Round X: WIN/LOSS → Balance: $Y"
# After the loop, print final balance and whether you profited.

# YOUR CODE HERE:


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

# TODO: Using list comprehensions (one line each):
# 1. Get a list of all draws (matches where hg == ag)
# 2. Get a list of total goals per match: [4, 0, 3, 4, 4]
# 3. Get a list of match strings for home wins only: ["Arsenal 3-1 Chelsea", ...]

# YOUR CODE HERE:
# draws =
# total_goals =
# home_win_strings =


print()
print("✅ Check: python3 01-python-fundamentals/04-loops/solution.py")
