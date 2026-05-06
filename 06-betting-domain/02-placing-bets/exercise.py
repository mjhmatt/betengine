# EXERCISE: Build the full bet placement flow

# TODO 1: Create the data structures (users, matches, markets, selections)
# with at least 2 users, 3 matches (1 upcoming, 1 live, 1 finished),
# and markets with selections for each match.

# YOUR CODE HERE:


# TODO 2: Write a place_bet function that validates ALL of:
# - Selection exists
# - Market is active
# - Match is upcoming (not live or finished)
# - Stake is between 1 and 10000
# - User has enough balance
# Then deducts balance and creates the bet.
# Raise specific exceptions for each failure case.

# YOUR CODE HERE:


# TODO 3: Test with these scenarios and print the result of each:
# a) Valid bet on an upcoming match (should succeed)
# b) Bet on a live match (should fail)
# c) Bet on a finished match (should fail)
# d) Bet with more than user's balance (should fail)
# e) Two valid bets in a row (balance should decrease twice)

# YOUR CODE HERE:
