# ============================================================
# LESSON 03 — Control Flow (learn.py)
# ============================================================

print("=" * 50)
print("PART 1: Basic if/elif/else")
print("=" * 50)

home_goals = 3
away_goals = 1

if home_goals > away_goals:
    result = "HOME_WIN"
elif away_goals > home_goals:
    result = "AWAY_WIN"
else:
    result = "DRAW"

print(f"Score: {home_goals}-{away_goals} → {result}")

print()
print("=" * 50)
print("PART 2: Multiple Conditions (and, or)")
print("=" * 50)

# Both teams scored?
if home_goals > 0 and away_goals > 0:
    print("Both Teams to Score: YES")
else:
    print("Both Teams to Score: NO")

# Was it a high-scoring game?
total_goals = home_goals + away_goals
if total_goals > 2:
    print(f"Over 2.5 goals: YES ({total_goals} goals)")
else:
    print(f"Over 2.5 goals: NO ({total_goals} goals)")

print()
print("=" * 50)
print("PART 3: Nested Conditions")
print("=" * 50)

# Classify the margin of victory
goal_diff = abs(home_goals - away_goals)  # abs = absolute value

if result == "DRAW":
    print("It was a draw — no margin")
else:
    if goal_diff == 1:
        margin = "narrow"
    elif goal_diff <= 3:
        margin = "comfortable"
    else:
        margin = "thrashing"
    print(f"{result} by a {margin} margin ({goal_diff} goals)")

print()
print("=" * 50)
print("PART 4: Betting Validation")
print("=" * 50)

# A real betting system needs lots of checks
stake = 50.0
user_balance = 1000.0
match_status = "upcoming"
odds = 2.1

if match_status != "upcoming":
    print("ERROR: Can only bet on upcoming matches")
elif stake <= 0:
    print("ERROR: Stake must be positive")
elif stake > user_balance:
    print("ERROR: Insufficient balance")
elif odds < 1.01:
    print("ERROR: Invalid odds")
else:
    payout = stake * odds
    print(f"Bet accepted! Potential payout: ${payout:.2f}")

print()
print("=" * 50)
print("PART 5: Ternary Expressions")
print("=" * 50)

# One-liner if/else
status = "FULL TIME" if home_goals + away_goals > 0 else "0-0 BORE DRAW"
print(status)

# Useful for quick assignments
label = "W" if result == "HOME_WIN" else "D" if result == "DRAW" else "L"
print(f"Form: {label}")

print()
print("✅ Done! Now try exercise.py")
