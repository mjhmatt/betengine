# ============================================================
# LESSON 05 — Functions (solution.py)
# ============================================================

print("EXERCISE 1: Odds Converter")
print("-" * 40)

def decimal_to_fractional(decimal_odds):
    fraction = decimal_odds - 1
    if fraction == 1.0:
        return "Evens (1/1)"
    return f"{fraction}/1"

print(decimal_to_fractional(2.0))   # Evens (1/1)
print(decimal_to_fractional(3.0))   # 2.0/1
print(decimal_to_fractional(1.5))   # 0.5/1

print()
print("EXERCISE 2: Bet Settlement")
print("-" * 40)

def settle_bet(stake, odds, prediction, home_goals, away_goals):
    if home_goals > away_goals:
        actual = "HOME_WIN"
    elif away_goals > home_goals:
        actual = "AWAY_WIN"
    else:
        actual = "DRAW"

    won = prediction == actual
    payout = stake * odds if won else 0
    profit = payout - stake

    return {"won": won, "payout": payout, "profit": profit}

print(settle_bet(50, 2.1, "HOME_WIN", 3, 1))
print(settle_bet(50, 2.1, "HOME_WIN", 0, 1))

print()
print("EXERCISE 3: Batch Settler")
print("-" * 40)

def settle_all_bets(bets, home_goals, away_goals):
    won_count = 0
    lost_count = 0
    net_profit = 0.0

    for bet in bets:
        result = settle_bet(
            bet["stake"], bet["odds"], bet["prediction"],
            home_goals, away_goals
        )
        if result["won"]:
            won_count += 1
        else:
            lost_count += 1
        net_profit += result["profit"]

    return {
        "total_bets": len(bets),
        "won": won_count,
        "lost": lost_count,
        "net_profit": round(net_profit, 2)
    }

bets = [
    {"prediction": "HOME_WIN", "stake": 50, "odds": 2.1},
    {"prediction": "DRAW",     "stake": 30, "odds": 3.5},
    {"prediction": "HOME_WIN", "stake": 20, "odds": 2.1},
]
print(settle_all_bets(bets, home_goals=2, away_goals=0))
