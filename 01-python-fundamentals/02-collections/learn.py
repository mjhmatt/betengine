# ============================================================
# LESSON 02 — Collections (learn.py)
# ============================================================
# Run:  python3 01-python-fundamentals/02-collections/learn.py
# ============================================================

print("=" * 50)
print("PART 1: Lists")
print("=" * 50)

# Creating a list
teams = ["Arsenal", "Chelsea", "Liverpool", "Man City", "Spurs"]
print(teams)

# Accessing by index (starts at 0!)
print(f"First team: {teams[0]}")      # Arsenal
print(f"Third team: {teams[2]}")      # Liverpool
print(f"Last team: {teams[-1]}")      # Spurs

# Length
print(f"Total teams: {len(teams)}")   # 5

# Checking membership
print(f"Arsenal in list? {'Arsenal' in teams}")   # True
print(f"Brighton in list? {'Brighton' in teams}")  # False

# Modifying
teams.append("Brighton")      # Add to end
print(f"After append: {teams}")

teams.remove("Spurs")         # Remove by value
print(f"After remove: {teams}")

# Slicing — get a sub-list
top_3 = teams[:3]             # First 3 items
print(f"Top 3: {top_3}")

# Sorting
goals = [3, 1, 0, 2, 4, 1]
goals.sort(reverse=True)      # Sort highest first
print(f"Goals (sorted): {goals}")

print()
print("=" * 50)
print("PART 2: Dictionaries")
print("=" * 50)

# Creating a dictionary
match = {
    "id": 1,
    "home_team": "Arsenal",
    "away_team": "Chelsea",
    "home_goals": 3,
    "away_goals": 1,
    "status": "finished",
}

# Accessing values
print(f"Home: {match['home_team']}")
print(f"Score: {match['home_goals']}-{match['away_goals']}")

# Safe access with .get()
print(f"Referee: {match.get('referee', 'Not assigned')}")

# Adding a new key
match["referee"] = "Michael Oliver"
print(f"Referee: {match['referee']}")

# Looping through a dict
print("\nAll match data:")
for key, value in match.items():
    print(f"  {key}: {value}")

# Getting just keys or just values
print(f"\nKeys: {list(match.keys())}")

print()
print("=" * 50)
print("PART 3: Lists of Dictionaries (IMPORTANT!)")
print("=" * 50)

# This is the pattern you'll use EVERYWHERE in the API
matches = [
    {"id": 1, "home": "Arsenal",   "away": "Chelsea",  "home_goals": 3, "away_goals": 1},
    {"id": 2, "home": "Liverpool", "away": "Man City",  "home_goals": 1, "away_goals": 2},
    {"id": 3, "home": "Spurs",     "away": "West Ham",  "home_goals": 0, "away_goals": 0},
    {"id": 4, "home": "Newcastle", "away": "Brighton",  "home_goals": 2, "away_goals": 1},
]

# Access specific match
print(f"Match 2: {matches[1]['home']} vs {matches[1]['away']}")

# Loop through all matches
print("\nAll results:")
for match in matches:
    print(f"  {match['home']} {match['home_goals']}-{match['away_goals']} {match['away']}")

# Count total goals across all matches
total = 0
for match in matches:
    total += match["home_goals"] + match["away_goals"]
print(f"\nTotal goals across all matches: {total}")

print()
print("=" * 50)
print("PART 4: Tuples & Sets")
print("=" * 50)

# Tuples — immutable (can't change)
final_score = (3, 1)
print(f"Score: {final_score[0]}-{final_score[1]}")

# Unpacking a tuple
home_g, away_g = final_score
print(f"Home scored {home_g}, Away scored {away_g}")

# Sets — unique items only
scorers = {"Saka", "Havertz", "Saka", "Martinelli", "Saka"}
print(f"Unique scorers: {scorers}")  # Saka only appears once
print(f"How many different scorers: {len(scorers)}")

print()
print("✅ Done! Now try exercise.py")
