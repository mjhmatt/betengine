# ============================================================
# LESSON 07 — Error Handling (learn.py)
# ============================================================

print("=" * 50)
print("PART 1: try / except")
print("=" * 50)

# Without error handling, this would crash the whole program:
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Caught: can't divide by zero!")

# Catching the error as a variable
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError as e:
    print(f"Caught: {e}")

print()
print("=" * 50)
print("PART 2: try / except / else / finally")
print("=" * 50)

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  Error: division by zero")
        return None
    else:
        print(f"  Success: {a}/{b} = {result}")
        return result
    finally:
        print("  (this always runs, error or not)")

safe_divide(10, 3)
print()
safe_divide(10, 0)

print()
print("=" * 50)
print("PART 3: Raising Exceptions")
print("=" * 50)

def validate_stake(stake):
    if not isinstance(stake, (int, float)):
        raise TypeError(f"Stake must be a number, got {type(stake).__name__}")
    if stake <= 0:
        raise ValueError(f"Stake must be positive, got {stake}")
    if stake > 10000:
        raise ValueError(f"Maximum stake is $10,000, got {stake}")
    return True

# Test valid
try:
    validate_stake(50)
    print("$50 stake: valid")
except (TypeError, ValueError) as e:
    print(f"$50 stake: {e}")

# Test invalid
for bad_value in [-10, 0, 50000, "fifty"]:
    try:
        validate_stake(bad_value)
    except (TypeError, ValueError) as e:
        print(f"  {bad_value!r}: {e}")

print()
print("=" * 50)
print("PART 4: Custom Exceptions")
print("=" * 50)

class BettingError(Exception):
    """Base exception for betting errors."""
    pass

class InsufficientFundsError(BettingError):
    pass

class MatchNotAvailableError(BettingError):
    pass

def place_bet(balance, stake, match_status):
    if match_status != "upcoming":
        raise MatchNotAvailableError(f"Match is {match_status}, cannot bet")
    if stake > balance:
        raise InsufficientFundsError(f"Need ${stake}, have ${balance}")
    return balance - stake

try:
    new_balance = place_bet(100, 50, "upcoming")
    print(f"Bet placed! New balance: ${new_balance}")
except BettingError as e:
    print(f"Bet rejected: {e}")

try:
    new_balance = place_bet(100, 50, "finished")
except BettingError as e:
    print(f"Bet rejected: {e}")

print()
print("✅ Done! Now try exercise.py")
