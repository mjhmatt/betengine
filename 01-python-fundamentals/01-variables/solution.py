# ============================================================
# LESSON 01 — Variables & Types (solution.py)
# ============================================================
# Don't look at this until you've tried exercise.py!
# ============================================================

print("EXERCISE 1: Match Data")
print("-" * 40)

home_team = "Liverpool"
away_team = "Man City"
home_goals = 2
away_goals = 2
is_finished = True
referee = "Michael Oliver"

print(f"Match: {home_team} vs {away_team}")
print(f"Score: {home_goals} - {away_goals}")
print(f"Final whistle: {is_finished}")
print(f"Referee: {referee}")

print()
print("EXERCISE 2: Betting Calculations")
print("-" * 40)

stake = 75.0
odds = 3.25
potential_payout = stake * odds
profit = potential_payout - stake

print(f"Stake: ${stake}")
print(f"Odds: {odds}")
print(f"Potential payout: ${potential_payout:.2f}")
print(f"Potential profit: ${profit:.2f}")

print()
print("EXERCISE 3: Updating Balance")
print("-" * 40)

balance = 500.0
balance -= stake
print(f"After placing bet: ${balance}")   # $425.0

balance += potential_payout
print(f"After winning: ${balance}")       # $668.75

print()
print("EXERCISE 4: Match Summary")
print("-" * 40)

attendance = 54000
result = "DRAW"

print(f"{home_team} {home_goals} - {away_goals} {away_team}")
print(f"Result: {result}")
print(f"Referee: {referee}")
print(f"Attendance: {attendance:,}")
