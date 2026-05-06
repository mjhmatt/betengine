# ============================================================
# LESSON 05 — Functions (learn.py)
# ============================================================

print("=" * 50)
print("PART 1: Basic Functions")
print("=" * 50)

def greet(team_name):
    """Print a greeting for a team."""
    print(f"Welcome, {team_name}!")

greet("Arsenal")
greet("Chelsea")

def calculate_payout(stake, odds):
    """Calculate the payout for a winning bet."""
    return stake * odds

payout = calculate_payout(50, 2.1)
print(f"Payout: ${payout}")

print()
print("=" * 50)
print("PART 2: Default Parameters")
print("=" * 50)

def place_bet(stake, odds, bet_type="single", odds_2=None):
    """Calculate payout for single or double bets."""
    if bet_type == "single":
        return stake * odds
    elif bet_type == "double":
        if odds_2 is None:
            print("ERROR: Double bets need odds_2")
            return 0
        return stake * odds * odds_2
    else:
        print(f"ERROR: Unknown bet type: {bet_type}")
        return 0

print(f"Single: ${place_bet(50, 2.1)}")
print(f"Double: ${place_bet(50, 2.1, bet_type='double', odds_2=1.5)}")

print()
print("=" * 50)
print("PART 3: Returning Multiple Values")
print("=" * 50)

def analyse_match(home_goals, away_goals):
    """Analyse a match and return result + stats."""
    total = home_goals + away_goals
    if home_goals > away_goals:
        result = "HOME_WIN"
    elif away_goals > home_goals:
        result = "AWAY_WIN"
    else:
        result = "DRAW"
    btts = home_goals > 0 and away_goals > 0
    return result, total, btts

result, total, btts = analyse_match(3, 1)
print(f"Result: {result}, Total goals: {total}, BTTS: {btts}")

print()
print("=" * 50)
print("PART 4: Functions Calling Functions")
print("=" * 50)

def get_match_result(home_goals, away_goals):
    if home_goals > away_goals:
        return "HOME_WIN"
    elif away_goals > home_goals:
        return "AWAY_WIN"
    return "DRAW"

def is_bet_winner(prediction, home_goals, away_goals):
    actual = get_match_result(home_goals, away_goals)
    return prediction == actual

def settle_bet(stake, odds, prediction, home_goals, away_goals):
    if is_bet_winner(prediction, home_goals, away_goals):
        payout = calculate_payout(stake, odds)
        return {"status": "WON", "payout": payout}
    return {"status": "LOST", "payout": 0}

result = settle_bet(50, 2.1, "HOME_WIN", 3, 1)
print(f"Bet result: {result}")

print()
print("✅ Done! Now try exercise.py")
