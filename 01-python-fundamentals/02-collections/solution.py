# ============================================================
# LESSON 02 — Collections (solution.py)
# ============================================================

print("EXERCISE 1: Team List")
print("-" * 40)

premier_league = ["Arsenal", "Chelsea", "Liverpool", "Man City", "Newcastle", "Brighton"]

print(f"First team: {premier_league[0]}")
print(f"Last team: {premier_league[-1]}")
print(f"Total teams: {len(premier_league)}")

premier_league.append("Aston Villa")
premier_league.remove("Chelsea")

print(f"Updated list: {premier_league}")
print(f"Now {len(premier_league)} teams")

print()
print("EXERCISE 2: Match Dictionary")
print("-" * 40)

my_match = {
    "home_team": "Arsenal",
    "away_team": "Chelsea",
    "home_goals": 2,
    "away_goals": 0,
    "stadium": "Emirates Stadium",
    "attendance": 60260,
}

print(f"{my_match['home_team']} {my_match['home_goals']}-{my_match['away_goals']} {my_match['away_team']}")
print(f"Venue: {my_match['stadium']} ({my_match['attendance']:,} fans)")

print()
print("EXERCISE 3: Bet Tracker")
print("-" * 40)

my_bets = [
    {"match": "Arsenal vs Chelsea",    "prediction": "HOME_WIN", "stake": 50.0, "odds": 2.1, "won": True},
    {"match": "Liverpool vs City",     "prediction": "DRAW",     "stake": 30.0, "odds": 3.5, "won": False},
    {"match": "Spurs vs West Ham",     "prediction": "AWAY_WIN", "stake": 20.0, "odds": 4.0, "won": True},
]

for bet in my_bets:
    status = "WON" if bet["won"] else "LOST"
    print(f"{bet['match']} | {bet['prediction']} | ${bet['stake']} @ {bet['odds']} | {status}")

total_profit = 0.0
for bet in my_bets:
    if bet["won"]:
        total_profit += (bet["stake"] * bet["odds"]) - bet["stake"]
    else:
        total_profit -= bet["stake"]

print(f"\nTotal profit/loss: ${total_profit:.2f}")  # $85.00
