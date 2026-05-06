users = {1: {"balance": 450}, 2: {"balance": 900}, 3: {"balance": 300}}
bets = [
    {"id": 1, "match_id": 1, "user_id": 1, "prediction": "HOME_WIN", "stake": 50, "odds": 2.1, "status": "pending"},
    {"id": 2, "match_id": 1, "user_id": 2, "prediction": "DRAW", "stake": 100, "odds": 3.25, "status": "pending"},
    {"id": 3, "match_id": 1, "user_id": 3, "prediction": "HOME_WIN", "stake": 30, "odds": 2.1, "status": "pending"},
    {"id": 4, "match_id": 2, "user_id": 1, "prediction": "AWAY_WIN", "stake": 40, "odds": 3.5, "status": "pending"},
    {"id": 5, "match_id": 2, "user_id": 2, "prediction": "DRAW", "stake": 60, "odds": 3.0, "status": "pending"},
]

def settle_match(match_id, home_goals, away_goals):
    if home_goals > away_goals: result = "HOME_WIN"
    elif away_goals > home_goals: result = "AWAY_WIN"
    else: result = "DRAW"

    match_bets = [b for b in bets if b["match_id"] == match_id and b["status"] == "pending"]
    summary = {"total_settled": 0, "won": 0, "lost": 0, "total_paid_out": 0}

    for bet in match_bets:
        summary["total_settled"] += 1
        if bet["prediction"] == result:
            bet["status"] = "won"
            payout = round(bet["stake"] * bet["odds"], 2)
            users[bet["user_id"]]["balance"] += payout
            summary["won"] += 1
            summary["total_paid_out"] += payout
        else:
            bet["status"] = "lost"
            summary["lost"] += 1

    print(f"Match {match_id} ({home_goals}-{away_goals} = {result}): {summary}")
    return summary

settle_match(1, 3, 1)
settle_match(2, 0, 0)

print("\nFinal balances:")
for uid, u in users.items():
    print(f"  User {uid}: ${u['balance']}")
