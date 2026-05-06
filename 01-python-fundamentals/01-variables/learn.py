# ============================================================
# LESSON 01 — Variables & Types (learn.py)
# ============================================================
# Run this file:  python3 01-python-fundamentals/01-variables/learn.py
#
# Read each section, predict what it will print, then check.
# ============================================================

print("=" * 50)
print("PART 1: Creating Variables")
print("=" * 50)

# Store data about a football match
home_team = "Arsenal"
away_team = "Chelsea"
home_goals = 3
away_goals = 1
is_finished = True
attendance = 60_123      # Underscores in numbers are just for readability
odds_home_win = 2.15

# Print them out
print(home_team)          # Arsenal
print(home_goals)         # 3
print(is_finished)        # True
print(attendance)         # 60123 (underscore disappears)
print(odds_home_win)      # 2.15

print()
print("=" * 50)
print("PART 2: Checking Types")
print("=" * 50)

# type() tells you what kind of data a variable holds
print(type(home_team))       # <class 'str'>
print(type(home_goals))      # <class 'int'>
print(type(odds_home_win))   # <class 'float'>
print(type(is_finished))     # <class 'bool'>
print(type(None))            # <class 'NoneType'>

print()
print("=" * 50)
print("PART 3: Arithmetic")
print("=" * 50)

stake = 50.0
odds = 2.15

# Calculate payout
payout = stake * odds
print(payout)               # 107.5

# Total goals in the match
total_goals = home_goals + away_goals
print(total_goals)          # 4

# Goal difference
goal_diff = home_goals - away_goals
print(goal_diff)            # 2

# Division examples
print(10 / 3)               # 3.3333... (true division)
print(10 // 3)              # 3 (integer division, no decimals)
print(10 % 3)               # 1 (remainder)

print()
print("=" * 50)
print("PART 4: f-strings (Formatted Strings)")
print("=" * 50)

# f-strings let you put variables inside text
# The 'f' before the quote is crucial!
print(f"Match: {home_team} vs {away_team}")
print(f"Score: {home_goals} - {away_goals}")
print(f"Full time: {is_finished}")
print(f"Attendance: {attendance:,}")   # :, adds comma separators → 60,123

# You can do maths inside f-strings
print(f"Total goals: {home_goals + away_goals}")
print(f"Bet ${stake} at {odds} → payout ${stake * odds}")

# Rounding decimals: :.2f means "2 decimal places"
print(f"Payout: ${payout:.2f}")        # $107.50

print()
print("=" * 50)
print("PART 5: Reassigning Variables")
print("=" * 50)

score = 0
print(f"Kickoff: {score}")

score = 1
print(f"Goal! {score}")

score += 1                  # Shorthand for: score = score + 1
print(f"Another! {score}")

score += 1
print(f"Hat trick! {score}")

# Works with other operators too:
balance = 1000.0
balance -= 50.0             # balance = balance - 50.0
print(f"After bet: ${balance}")   # $950.0

balance += 107.50           # Won the bet!
print(f"After win: ${balance}")   # $1057.5

print()
print("=" * 50)
print("PART 6: String Operations")
print("=" * 50)

team = "arsenal"
print(team.upper())          # ARSENAL
print(team.capitalize())     # Arsenal
print(team.title())          # Arsenal

full = "  Arsenal FC  "
print(full.strip())          # "Arsenal FC" (removes whitespace)

print(len("Arsenal"))        # 7 (number of characters)

# Checking contents
print("ars" in "arsenal")    # True
print("xyz" in "arsenal")    # False

print()
print("✅ Done! Now try exercise.py")
