# ============================================================
# LESSON 03 — Control Flow (exercise.py)
# ============================================================

print("EXERCISE 1: Match Result Classifier")
print("-" * 40)

# TODO: Given these scores, determine the result
# Print "HOME_WIN", "AWAY_WIN", or "DRAW"
home_goals = 1
away_goals = 1

# YOUR CODE HERE:


print()
print("EXERCISE 2: Bet Validator")
print("-" * 40)

# TODO: Check ALL of these conditions before accepting a bet.
# Print the specific error, or "Bet accepted!" if all pass.
#
# Rules:
# - match_status must be "upcoming" (error: "Match not available")
# - stake must be greater than 0 (error: "Invalid stake")
# - stake must be <= user_balance (error: "Insufficient funds")
# - prediction must be one of: "HOME_WIN", "AWAY_WIN", "DRAW"
#   (error: "Invalid prediction")

match_status = "upcoming"
stake = 75.0
user_balance = 50.0    # Not enough!
prediction = "HOME_WIN"

# YOUR CODE HERE:


print()
print("EXERCISE 3: Odds Formatter")
print("-" * 40)

# TODO: Convert decimal odds to a description:
# odds < 1.5  → "Heavy favourite"
# 1.5 to 2.0  → "Favourite"
# 2.0 to 3.0  → "Slight favourite"
# 3.0 to 5.0  → "Underdog"
# 5.0+        → "Long shot"

odds = 3.75

# YOUR CODE HERE:


print()
print("EXERCISE 4: Goal Classification")
print("-" * 40)

# TODO: For each match below, print:
# "[home] [hg]-[ag] [away] | [RESULT] | [BTTS] | [O/U 2.5]"
# Where:
# - RESULT is HOME_WIN / AWAY_WIN / DRAW
# - BTTS is "BTTS:Yes" if both teams scored, else "BTTS:No"
# - O/U is "Over 2.5" if total > 2, else "Under 2.5"

matches = [
    {"home": "Arsenal",   "away": "Chelsea",  "hg": 3, "ag": 1},
    {"home": "Liverpool", "away": "Everton",  "hg": 0, "ag": 0},
    {"home": "Spurs",     "away": "West Ham", "hg": 1, "ag": 2},
]

# YOUR CODE HERE:


print()
print("✅ Check: python3 01-python-fundamentals/03-control-flow/solution.py")
