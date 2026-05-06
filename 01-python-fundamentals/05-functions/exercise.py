# ============================================================
# LESSON 05 — Functions (exercise.py)
# ============================================================

print("EXERCISE 1: Odds Converter")
print("-" * 40)

# TODO: Write a function called 'decimal_to_fractional' that converts
# decimal odds to a description.
# Examples:
#   decimal_to_fractional(2.0) → "Evens (1/1)"
#   decimal_to_fractional(3.0) → "2/1"
#   decimal_to_fractional(1.5) → "1/2"
# Formula: fractional = decimal - 1, express as fraction
# Hint: for simplicity, just return f"{decimal - 1}/1" for now

# YOUR CODE HERE:


print()
print("EXERCISE 2: Bet Settlement Function")
print("-" * 40)

# TODO: Write a function called 'settle_bet' that takes:
#   - stake (float)
#   - odds (float)
#   - prediction (string: "HOME_WIN", "AWAY_WIN", or "DRAW")
#   - home_goals (int)
#   - away_goals (int)
#
# It should return a dictionary:
#   {"won": True/False, "payout": amount, "profit": amount}
# If won: payout = stake * odds, profit = payout - stake
# If lost: payout = 0, profit = -stake

# YOUR CODE HERE:


# Uncomment to test:
# print(settle_bet(50, 2.1, "HOME_WIN", 3, 1))   # won, payout=105, profit=55
# print(settle_bet(50, 2.1, "HOME_WIN", 0, 1))   # lost, payout=0, profit=-50

print()
print("EXERCISE 3: Batch Settler")
print("-" * 40)

# TODO: Write a function called 'settle_all_bets' that takes a list of
# bet dicts and match results, settles each one, and returns a summary.
#
# Input: list of {"prediction": str, "stake": float, "odds": float}
#        plus home_goals and away_goals
# Output: {"total_bets": N, "won": N, "lost": N, "net_profit": X}

bets = [
    {"prediction": "HOME_WIN", "stake": 50, "odds": 2.1},
    {"prediction": "DRAW",     "stake": 30, "odds": 3.5},
    {"prediction": "HOME_WIN", "stake": 20, "odds": 2.1},
]
# Match ended 2-0 (HOME_WIN)

# YOUR CODE HERE:


# Uncomment to test:
# print(settle_all_bets(bets, home_goals=2, away_goals=0))

print()
print("✅ Check: python3 01-python-fundamentals/05-functions/solution.py")
