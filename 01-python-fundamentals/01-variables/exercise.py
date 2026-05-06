# ============================================================
# LESSON 01 — Variables & Types (exercise.py)
# ============================================================
# Complete each TODO. Run this file after each change to test.
# Run:  python3 01-python-fundamentals/01-variables/exercise.py
# ============================================================

print("EXERCISE 1: Match Data")
print("-" * 40)

# TODO: Create variables for a football match:
# - home_team (string): "Liverpool"
# - away_team (string): "Man City"
# - home_goals (int): 2
# - away_goals (int): 2
# - is_finished (bool): True
# - referee (string): "Michael Oliver"

# YOUR CODE HERE:


# Uncomment these lines (remove the #) to test:
# print(f"Match: {home_team} vs {away_team}")
# print(f"Score: {home_goals} - {away_goals}")
# print(f"Final whistle: {is_finished}")
# print(f"Referee: {referee}")

print()
print("EXERCISE 2: Betting Calculations")
print("-" * 40)

# TODO: A user places a bet.
# Create these variables:
# - stake: 75.0 (how much they bet)
# - odds: 3.25 (decimal odds)
# - potential_payout: stake multiplied by odds
# - profit: potential_payout minus stake

# YOUR CODE HERE:


# Uncomment to test:
# print(f"Stake: ${stake}")
# print(f"Odds: {odds}")
# print(f"Potential payout: ${potential_payout:.2f}")
# print(f"Potential profit: ${profit:.2f}")

print()
print("EXERCISE 3: Updating Balance")
print("-" * 40)

# TODO:
# 1. Create a variable called 'balance' set to 500.0
# 2. Subtract the stake (75.0) from balance using -=
# 3. Print the balance (should be 425.0)
# 4. The bet won! Add the potential_payout to balance using +=
# 5. Print the new balance

# YOUR CODE HERE:


print()
print("EXERCISE 4: Match Summary")
print("-" * 40)

# TODO: Using ONLY the variables you created above, print this exact output:
#
#   Liverpool 2 - 2 Man City
#   Result: DRAW
#   Referee: Michael Oliver
#   Attendance: 54,000
#
# Hints:
# - You'll need to create an 'attendance' variable (int): 54000
# - Use f-strings with {attendance:,} for the comma formatting
# - You'll need a 'result' variable (string): "DRAW"

# YOUR CODE HERE:


print()
print("✅ All done? Check your work: python3 01-python-fundamentals/01-variables/solution.py")
