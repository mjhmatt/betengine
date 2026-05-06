# SOLUTION: Odds & Markets

def decimal_to_fractional(odds):
    frac = odds - 1
    # Multiply by 2 to avoid decimals for common cases
    num = int(frac * 2)
    den = 2
    # Simplify
    from math import gcd
    g = gcd(num, den)
    return f"{num // g}/{den // g}"

print("Fractional conversions:")
for o in [1.5, 2.0, 2.5, 3.0, 4.0]:
    print(f"  {o} → {decimal_to_fractional(o)}")


def calculate_margin(selections):
    total_prob = sum(1 / s["odds"] for s in selections)
    return round((total_prob - 1) * 100, 2)


match_markets = {
    "1X2": [
        {"name": "Home", "odds": 1.95},
        {"name": "Draw", "odds": 3.40},
        {"name": "Away", "odds": 4.00},
    ],
    "OVER_UNDER_2_5": [
        {"name": "Over 2.5", "odds": 1.72},
        {"name": "Under 2.5", "odds": 2.10},
    ],
    "BTTS": [
        {"name": "Yes", "odds": 1.80},
        {"name": "No", "odds": 2.00},
    ],
}

print("\nMargins:")
for mtype, sels in match_markets.items():
    print(f"  {mtype}: {calculate_margin(sels)}%")


def settle_market(market_type, selections, home_goals, away_goals):
    if market_type == "1X2":
        if home_goals > away_goals: return "Home"
        if away_goals > home_goals: return "Away"
        return "Draw"
    elif market_type == "OVER_UNDER_2_5":
        return "Over 2.5" if (home_goals + away_goals) > 2 else "Under 2.5"
    elif market_type == "BTTS":
        return "Yes" if home_goals > 0 and away_goals > 0 else "No"

print("\nSettlement (3-1):")
for mtype in match_markets:
    winner = settle_market(mtype, match_markets[mtype], 3, 1)
    print(f"  {mtype}: {winner}")
