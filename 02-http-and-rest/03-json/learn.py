import json

print("=" * 50)
print("PART 1: Python dict → JSON string")
print("=" * 50)

match = {
    "id": 1,
    "home_team": "Arsenal",
    "away_team": "Chelsea",
    "kickoff": "2026-05-10T15:00:00Z",
    "odds": {"home": 2.1, "draw": 3.2, "away": 3.5},
    "is_finished": False,
    "referee": None
}

json_str = json.dumps(match, indent=2)
print(json_str)
# Notice: True→true, False→false, None→null

print()
print("=" * 50)
print("PART 2: JSON string → Python dict")
print("=" * 50)

raw = '''{"team": "Arsenal", "wins": 25, "champion": true}'''
data = json.loads(raw)
print(f"Team: {data['team']}")
print(f"Wins: {data['wins']}")
print(f"Champion: {data['champion']}")  # true became True

print()
print("=" * 50)
print("PART 3: File I/O")
print("=" * 50)

# Write
fixtures = [
    {"home": "Arsenal", "away": "Chelsea", "date": "2026-05-10"},
    {"home": "Liverpool", "away": "City", "date": "2026-05-10"},
]

with open("fixtures.json", "w") as f:
    json.dump(fixtures, f, indent=2)
print("Wrote fixtures.json")

# Read back
with open("fixtures.json") as f:
    loaded = json.load(f)

for fix in loaded:
    print(f"  {fix['home']} vs {fix['away']} on {fix['date']}")

# Clean up
import os
os.remove("fixtures.json")

print()
print("✅ Module 02 complete! Next: Module 03 — FastAPI")
