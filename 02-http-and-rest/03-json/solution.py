import json

print("TODO 1:")
bets = [
    {"match": "Arsenal vs Chelsea", "prediction": "HOME_WIN", "stake": 50, "odds": 2.1, "placed_at": "2026-05-10T14:00:00Z"},
    {"match": "Liverpool vs City", "prediction": "DRAW", "stake": 30, "odds": 3.5, "placed_at": "2026-05-10T14:05:00Z"},
    {"match": "Spurs vs West Ham", "prediction": "AWAY_WIN", "stake": 20, "odds": 4.0, "placed_at": "2026-05-10T14:10:00Z"},
]
print(json.dumps(bets, indent=2))

print("\nTODO 2:")
with open("my_bets.json", "w") as f:
    json.dump(bets, f, indent=2)

with open("my_bets.json") as f:
    loaded = json.load(f)

for bet in loaded:
    print(f"  {bet['match']}: {bet['prediction']} ${bet['stake']} @ {bet['odds']}")

import os
os.remove("my_bets.json")

print("\nTODO 3:")
api_response = """
{
  "match": {
    "id": 42,
    "home": {"name": "Arsenal", "goals": 2},
    "away": {"name": "Chelsea", "goals": 1},
    "minute": 67,
    "status": "live"
  }
}
"""
data = json.loads(api_response)
match = data["match"]
home = match["home"]
away = match["away"]

if home["goals"] > away["goals"]:
    winning = home["name"]
elif away["goals"] > home["goals"]:
    winning = away["name"]
else:
    winning = "Nobody (draw)"

print(f"{home['name']} {home['goals']}-{away['goals']} {away['name']} ({match['minute']}min)")
print(f"Currently winning: {winning}")
