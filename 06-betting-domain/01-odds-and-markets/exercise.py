# ============================================================
# EXERCISE: Odds & Markets
# ============================================================

# TODO 1: Write a function decimal_to_fractional(odds: float) -> str
# that converts decimal odds to fractional format:
# 2.0 → "1/1" (evens), 3.0 → "2/1", 1.5 → "1/2", 2.5 → "3/2"
# Hint: numerator = odds - 1, denominator = 1
# Multiply both by 2 (or find common denominator) to avoid decimals

# YOUR CODE HERE:


# TODO 2: Write a function calculate_margin(selections: list) -> float
# that takes a list of {"odds": X} dicts and returns the bookmaker's
# margin as a percentage (sum of 1/odds - 1) * 100

# YOUR CODE HERE:


# TODO 3: Create a complete set of markets for a match
# "Liverpool vs Man City"
# Include: 1X2, Over/Under 2.5, Both Teams To Score
# Make sure the odds are realistic (margins between 5-10%)

# YOUR CODE HERE:


# TODO 4: Write a function settle_market(market_type, selections, home_goals, away_goals)
# that takes a market type and returns the name of the winning selection.
# For "1X2": Home if home > away, Draw if equal, Away if away > home
# For "OVER_UNDER_2_5": "Over 2.5" if total > 2, else "Under 2.5"
# For "BTTS": "Yes" if both > 0, else "No"

# YOUR CODE HERE:
