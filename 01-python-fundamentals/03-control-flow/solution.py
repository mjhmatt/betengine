# ============================================================
# LESSON 03 — Control Flow (solution.py)
# ============================================================

print("EXERCISE 1: Match Result Classifier")
print("-" * 40)

home_goals = 1
away_goals = 1

if home_goals > away_goals:
    result = "HOME_WIN"
elif away_goals > home_goals:
    result = "AWAY_WIN"
else:
    result = "DRAW"
print(f"Result: {result}")

print()
print("EXERCISE 2: Bet Validator")
print("-" * 40)

match_status = "upcoming"
stake = 75.0
user_balance = 50.0
prediction = "HOME_WIN"

if match_status != "upcoming":
    print("Match not available")
elif stake <= 0:
    print("Invalid stake")
elif stake > user_balance:
    print("Insufficient funds")
elif prediction not in ("HOME_WIN", "AWAY_WIN", "DRAW"):
    print("Invalid prediction")
else:
    print("Bet accepted!")

print()
print("EXERCISE 3: Odds Formatter")
print("-" * 40)

odds = 3.75

if odds < 1.5:
    desc = "Heavy favourite"
elif odds < 2.0:
    desc = "Favourite"
elif odds < 3.0:
    desc = "Slight favourite"
elif odds < 5.0:
    desc = "Underdog"
else:
    desc = "Long shot"
print(f"Odds {odds} → {desc}")

print()
print("EXERCISE 4: Goal Classification")
print("-" * 40)

matches = [
    {"home": "Arsenal",   "away": "Chelsea",  "hg": 3, "ag": 1},
    {"home": "Liverpool", "away": "Everton",  "hg": 0, "ag": 0},
    {"home": "Spurs",     "away": "West Ham", "hg": 1, "ag": 2},
]

for m in matches:
    if m["hg"] > m["ag"]:
        result = "HOME_WIN"
    elif m["ag"] > m["hg"]:
        result = "AWAY_WIN"
    else:
        result = "DRAW"

    btts = "BTTS:Yes" if m["hg"] > 0 and m["ag"] > 0 else "BTTS:No"
    ou = "Over 2.5" if m["hg"] + m["ag"] > 2 else "Under 2.5"

    print(f"{m['home']} {m['hg']}-{m['ag']} {m['away']} | {result} | {btts} | {ou}")
