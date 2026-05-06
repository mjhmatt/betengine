# ============================================================
# LESSON 07 — Error Handling (exercise.py)
# ============================================================

print("EXERCISE 1: Safe Input Parser")
print("-" * 40)

# TODO: Write a function 'parse_odds' that takes a string and
# converts it to a float. Handle errors:
# - If it's not a valid number: return None and print "Invalid odds format"
# - If the number is <= 1.0: raise ValueError("Odds must be greater than 1.0")
# Hint: use float() to convert, it raises ValueError on bad input

# YOUR CODE HERE:


# Uncomment to test:
# print(parse_odds("2.5"))     # 2.5
# print(parse_odds("abc"))     # Invalid odds format, None
# print(parse_odds("0.5"))     # raises ValueError

print()
print("EXERCISE 2: Custom Exceptions")
print("-" * 40)

# TODO: Create these custom exception classes:
# - BetError(Exception) — base class
# - InvalidStakeError(BetError)
# - InvalidPredictionError(BetError)
# - InsufficientBalanceError(BetError)
#
# Then write a function 'validate_bet' that takes
# (stake, prediction, balance) and raises the appropriate
# exception if any validation fails.

# YOUR CODE HERE:


# Test cases:
# validate_bet(50, "HOME_WIN", 1000)   → should pass
# validate_bet(-10, "HOME_WIN", 1000)  → InvalidStakeError
# validate_bet(50, "MAYBE", 1000)      → InvalidPredictionError
# validate_bet(500, "HOME_WIN", 100)   → InsufficientBalanceError

print()
print("✅ Check: python3 01-python-fundamentals/07-errors/solution.py")
