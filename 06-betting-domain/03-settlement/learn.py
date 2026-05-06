print("=" * 50)
print("Match Settlement")
print("=" * 50)
print("""
When a match finishes, the admin:
1. Sets the final score
2. System determines winning selections for each market
3. All pending bets are settled (won/lost)
4. Winners' balances are credited
""")

users = {1: {"balance": 450.0}, 2: {"balance": 900.0}}
bets = [
    {"id": 1, "user_id": 1, "prediction": "HOME_WIN", "stake": 50, "odds": 2.1, "payout": 105, "status": "pending"},
    {"id": 2, "user_id": 2, "prediction": "DRAW",     "stake": 100, "odds": 3.25, "payout": 325, "status": "pending"},
    {"id": 3, "user_id": 1, "prediction": "HOME_WIN", "stake": 30, "odds": 2.1, "payout": 63, "status": "pending"},
]

def determine_result(home_goals, away_goals):
    if home_goals > away_goals: return "HOME_WIN"
    if away_goals > home_goals: return "AWAY_WIN"
    return "DRAW"

def settle_match(bets, home_goals, away_goals):
    result = determine_result(home_goals, away_goals)
    print(f"Score: {home_goals}-{away_goals} → {result}")
    settled = {"won": 0, "lost": 0, "total_paid": 0}

    for bet in bets:
        if bet["status"] != "pending":
            continue
        if bet["prediction"] == result:
            bet["status"] = "won"
            users[bet["user_id"]]["balance"] += bet["payout"]
            settled["won"] += 1
            settled["total_paid"] += bet["payout"]
            print(f"  Bet #{bet['id']}: WON → +${bet['payout']} to user {bet['user_id']}")
        else:
            bet["status"] = "lost"
            settled["lost"] += 1
            print(f"  Bet #{bet['id']}: LOST")

    return settled

result = settle_match(bets, 3, 1)
print(f"\nSettled: {result['won']} won, {result['lost']} lost, ${result['total_paid']} paid out")
for uid, u in users.items():
    print(f"User {uid} balance: ${u['balance']}")
