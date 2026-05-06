# EXERCISE: Build user dashboard stats

# TODO 1: Write calculate_stats(bets) that returns a full stats dict
# TODO 2: Write filter_bets(bets, status=None, min_stake=None, max_stake=None)
# TODO 3: Write a streak calculator: longest_winning_streak(bets)
# TODO 4: Write best_bet(bets) that returns the most profitable single bet

# Test data:
bets = [
    {"id": 1, "stake": 50, "odds": 2.1, "status": "won"},
    {"id": 2, "stake": 100, "odds": 3.25, "status": "lost"},
    {"id": 3, "stake": 30, "odds": 2.1, "status": "won"},
    {"id": 4, "stake": 40, "odds": 3.5, "status": "lost"},
    {"id": 5, "stake": 25, "odds": 1.8, "status": "won"},
    {"id": 6, "stake": 60, "odds": 2.0, "status": "pending"},
    {"id": 7, "stake": 75, "odds": 4.0, "status": "won"},
    {"id": 8, "stake": 20, "odds": 2.5, "status": "lost"},
]

# YOUR CODE HERE:
