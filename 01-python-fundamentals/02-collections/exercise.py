# ============================================================
# LESSON 02 — Collections (exercise.py)
# ============================================================
# Run:  python3 01-python-fundamentals/02-collections/exercise.py
# ============================================================

print("EXERCISE 1: Team List")
print("-" * 40)

# TODO: Create a list called 'premier_league' with these 6 teams:
# "Arsenal", "Chelsea", "Liverpool", "Man City", "Newcastle", "Brighton"

# YOUR CODE HERE:


# Uncomment to test:
# print(f"First team: {premier_league[0]}")          # Arsenal
# print(f"Last team: {premier_league[-1]}")           # Brighton
# print(f"Total teams: {len(premier_league)}")        # 6

# TODO: Add "Aston Villa" to the end of the list
# YOUR CODE HERE:

# TODO: Remove "Chelsea" from the list
# YOUR CODE HERE:

# Uncomment to test:
# print(f"Updated list: {premier_league}")
# print(f"Now {len(premier_league)} teams")           # 6

print()
print("EXERCISE 2: Match Dictionary")
print("-" * 40)

# TODO: Create a dictionary called 'my_match' with these keys:
# "home_team": "Arsenal"
# "away_team": "Chelsea"
# "home_goals": 2
# "away_goals": 0
# "stadium": "Emirates Stadium"
# "attendance": 60260

# YOUR CODE HERE:


# Uncomment to test:
# print(f"{my_match['home_team']} {my_match['home_goals']}-{my_match['away_goals']} {my_match['away_team']}")
# print(f"Venue: {my_match['stadium']} ({my_match['attendance']:,} fans)")

print()
print("EXERCISE 3: Bet Tracker (List of Dicts)")
print("-" * 40)

# TODO: Create a list called 'my_bets' containing 3 bet dictionaries.
# Each bet should have: "match" (string), "prediction" (string),
# "stake" (float), "odds" (float), "won" (bool)
#
# Bet 1: Arsenal vs Chelsea, HOME_WIN, stake 50, odds 2.1, won True
# Bet 2: Liverpool vs City, DRAW, stake 30, odds 3.5, won False
# Bet 3: Spurs vs West Ham, AWAY_WIN, stake 20, odds 4.0, won True

# YOUR CODE HERE:


# TODO: Loop through my_bets and print each one like:
# "Arsenal vs Chelsea | HOME_WIN | $50 @ 2.1 | WON"
# Hint: use "WON" if bet["won"] else "LOST"

# YOUR CODE HERE:


# TODO: Calculate total profit/loss across all bets
# If won: profit = (stake * odds) - stake
# If lost: profit = -stake
# Print the total

# YOUR CODE HERE:


print()
print("✅ Check your work: python3 01-python-fundamentals/02-collections/solution.py")
