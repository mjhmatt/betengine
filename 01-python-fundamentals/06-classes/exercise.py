# ============================================================
# LESSON 06 — Classes (exercise.py)
# ============================================================

print("EXERCISE 1: User Class")
print("-" * 40)

# TODO: Create a User class with:
# - __init__ takes: username, email, balance (default 1000.0)
# - method: deposit(amount) → adds to balance
# - method: withdraw(amount) → subtracts if sufficient funds, else print error
# - property: is_broke → True if balance <= 0
# - __str__ → "username ($balance)"

# YOUR CODE HERE:


# Uncomment to test:
# user = User("punter123", "punter@email.com")
# print(user)                    # punter123 ($1000.0)
# user.withdraw(200)
# print(user)                    # punter123 ($800.0)
# user.withdraw(900)             # Error: insufficient funds
# print(f"Is broke: {user.is_broke}")  # False

print()
print("EXERCISE 2: BettingSlip Class")
print("-" * 40)

# TODO: Create a BettingSlip class that holds multiple bets.
# - __init__: takes user (User object), creates empty bets list
# - method: add_bet(prediction, stake, odds) → creates a dict and appends
#           but first checks user has enough balance, deducts stake
# - property: total_stake → sum of all stakes
# - property: potential_total_payout → sum of all (stake * odds)
# - __str__ → "BettingSlip: X bets, total stake: $Y"

# YOUR CODE HERE:


# Uncomment to test:
# user = User("punter123", "punter@email.com", balance=200.0)
# slip = BettingSlip(user)
# slip.add_bet("HOME_WIN", 50, 2.1)
# slip.add_bet("DRAW", 30, 3.5)
# print(slip)
# print(f"Total stake: ${slip.total_stake}")
# print(f"Potential payout: ${slip.potential_total_payout}")
# print(f"User balance: ${user.balance}")

print()
print("✅ Check: python3 01-python-fundamentals/06-classes/solution.py")
