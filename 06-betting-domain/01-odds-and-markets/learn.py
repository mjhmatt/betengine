# ============================================================
# LESSON: Odds & Markets (learn.py)
# ============================================================

print("=" * 50)
print("How Betting Odds Work")
print("=" * 50)

# DECIMAL ODDS (used in Europe/Australia)
# Odds of 2.50 means: for every $1 you bet, you get $2.50 back if you win
# Payout = stake × odds
# Profit = payout - stake

stake = 50.0
odds = 2.50
payout = stake * odds
profit = payout - stake
print(f"Stake: ${stake}")
print(f"Odds: {odds}")
print(f"Payout if win: ${payout}")
print(f"Profit if win: ${profit}")
print(f"Loss if lose: -${stake}")

print()
print("=" * 50)
print("Implied Probability")
print("=" * 50)

# Odds tell you the implied probability of an outcome
# Implied probability = 1 / decimal_odds

def implied_probability(odds):
    return round(1 / odds * 100, 1)

home_odds = 2.10
draw_odds = 3.25
away_odds = 3.50

print(f"Home win ({home_odds}): {implied_probability(home_odds)}%")
print(f"Draw ({draw_odds}): {implied_probability(draw_odds)}%")
print(f"Away win ({away_odds}): {implied_probability(away_odds)}%")

# These add up to MORE than 100% — the extra is the bookmaker's margin
total = implied_probability(home_odds) + implied_probability(draw_odds) + implied_probability(away_odds)
print(f"Total: {total}%  (margin: {round(total - 100, 1)}%)")

print()
print("=" * 50)
print("Market Types")
print("=" * 50)

print("""
1X2 (Match Result):
  Home Win | Draw | Away Win

Over/Under 2.5 Goals:
  Over 2.5 (3+ goals) | Under 2.5 (0-2 goals)

Both Teams to Score:
  Yes | No

Correct Score:
  1-0 | 2-1 | 0-0 | etc.

Each market has multiple SELECTIONS (the things you can bet on).
Each selection has its own ODDS.
""")

# Data model
match_markets = {
    "match": "Arsenal vs Chelsea",
    "markets": [
        {
            "type": "1X2",
            "selections": [
                {"name": "Home", "odds": 2.10},
                {"name": "Draw", "odds": 3.25},
                {"name": "Away", "odds": 3.50},
            ]
        },
        {
            "type": "OVER_UNDER_2_5",
            "selections": [
                {"name": "Over 2.5", "odds": 1.85},
                {"name": "Under 2.5", "odds": 1.95},
            ]
        },
    ]
}

print(f"\nMarkets for {match_markets['match']}:")
for market in match_markets["markets"]:
    print(f"  {market['type']}:")
    for sel in market["selections"]:
        prob = implied_probability(sel["odds"])
        print(f"    {sel['name']:15s} odds: {sel['odds']}  ({prob}%)")

print()
print("✅ Done! Now try exercise.py")
