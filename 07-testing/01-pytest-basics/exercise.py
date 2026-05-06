# ============================================================
# EXERCISE: Write Tests
# ============================================================
# Run: pytest 07-testing/01-pytest-basics/exercise.py -v
# ============================================================

import pytest

# --- Functions to test (don't modify these) ---

def validate_stake(stake):
    if not isinstance(stake, (int, float)):
        raise TypeError("Stake must be a number")
    if stake <= 0:
        raise ValueError("Stake must be positive")
    if stake > 10000:
        raise ValueError("Stake exceeds maximum")
    return True

def calculate_profit(stake, odds, won):
    if won:
        return round(stake * odds - stake, 2)
    return -stake

def get_win_rate(bets):
    settled = [b for b in bets if b["status"] in ("won", "lost")]
    if not settled:
        return 0.0
    wins = sum(1 for b in settled if b["status"] == "won")
    return round(wins / len(settled) * 100, 1)


# TODO 1: Write tests for validate_stake:
# - test_valid_stake: 50 should return True
# - test_zero_stake: 0 should raise ValueError
# - test_negative_stake: -10 should raise ValueError
# - test_over_max_stake: 50000 should raise ValueError
# - test_string_stake: "fifty" should raise TypeError
# Hint: use pytest.raises(ValueError) for testing exceptions

# YOUR TESTS HERE:


# TODO 2: Write tests for calculate_profit:
# - test_profit_win: stake=50, odds=2.1, won=True → 55.0
# - test_profit_loss: stake=50, odds=2.1, won=False → -50
# - test_profit_evens: stake=100, odds=2.0, won=True → 100.0

# YOUR TESTS HERE:


# TODO 3: Write tests for get_win_rate:
# - test_all_wins: 3 won bets → 100.0
# - test_all_losses: 3 lost bets → 0.0
# - test_mixed: 2 won, 1 lost → 66.7
# - test_with_pending: pending bets should be ignored
# - test_empty: empty list → 0.0

# YOUR TESTS HERE:


# TODO 4: Create a fixture called 'bet_history' that returns a list of
# 5 bets (mix of won, lost, pending). Use it in at least 2 tests.

# YOUR TESTS HERE:
