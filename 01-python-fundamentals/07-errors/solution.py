# ============================================================
# LESSON 07 — Error Handling (solution.py)
# ============================================================

print("EXERCISE 1: Safe Input Parser")
print("-" * 40)

def parse_odds(value):
    try:
        odds = float(value)
    except ValueError:
        print("Invalid odds format")
        return None
    if odds <= 1.0:
        raise ValueError("Odds must be greater than 1.0")
    return odds

print(parse_odds("2.5"))
print(parse_odds("abc"))
try:
    print(parse_odds("0.5"))
except ValueError as e:
    print(f"Error: {e}")

print()
print("EXERCISE 2: Custom Exceptions")
print("-" * 40)

class BetError(Exception):
    pass

class InvalidStakeError(BetError):
    pass

class InvalidPredictionError(BetError):
    pass

class InsufficientBalanceError(BetError):
    pass

VALID_PREDICTIONS = {"HOME_WIN", "AWAY_WIN", "DRAW"}

def validate_bet(stake, prediction, balance):
    if stake <= 0:
        raise InvalidStakeError(f"Stake must be positive, got {stake}")
    if prediction not in VALID_PREDICTIONS:
        raise InvalidPredictionError(f"Invalid: {prediction}. Use: {VALID_PREDICTIONS}")
    if stake > balance:
        raise InsufficientBalanceError(f"Need ${stake}, have ${balance}")
    print(f"Bet validated: {prediction} for ${stake}")

tests = [
    (50, "HOME_WIN", 1000),
    (-10, "HOME_WIN", 1000),
    (50, "MAYBE", 1000),
    (500, "HOME_WIN", 100),
]

for stake, pred, bal in tests:
    try:
        validate_bet(stake, pred, bal)
    except BetError as e:
        print(f"  {type(e).__name__}: {e}")
