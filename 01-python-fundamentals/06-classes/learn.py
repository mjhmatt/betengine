# ============================================================
# LESSON 06 — Classes & Objects (learn.py)
# ============================================================

print("=" * 50)
print("PART 1: Basic Class")
print("=" * 50)

class Team:
    def __init__(self, name, league):
        self.name = name
        self.league = league
        self.played = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0

    def record_result(self, result):
        self.played += 1
        if result == "W":
            self.wins += 1
        elif result == "D":
            self.draws += 1
        elif result == "L":
            self.losses += 1

    @property
    def points(self):
        return (self.wins * 3) + (self.draws * 1)

    def __str__(self):
        return f"{self.name} ({self.league}) — {self.points} pts"

arsenal = Team("Arsenal", "Premier League")
arsenal.record_result("W")
arsenal.record_result("W")
arsenal.record_result("D")
arsenal.record_result("L")

print(arsenal)
print(f"  P:{arsenal.played} W:{arsenal.wins} D:{arsenal.draws} L:{arsenal.losses}")

print()
print("=" * 50)
print("PART 2: Match & Bet Classes")
print("=" * 50)

class Match:
    def __init__(self, home, away):
        self.home = home
        self.away = away
        self.home_goals = 0
        self.away_goals = 0
        self.status = "upcoming"

    def set_score(self, home_goals, away_goals):
        self.home_goals = home_goals
        self.away_goals = away_goals
        self.status = "finished"

    @property
    def result(self):
        if self.status != "finished":
            return "PENDING"
        if self.home_goals > self.away_goals:
            return "HOME_WIN"
        elif self.away_goals > self.home_goals:
            return "AWAY_WIN"
        return "DRAW"

    def __str__(self):
        if self.status == "finished":
            return f"{self.home} {self.home_goals}-{self.away_goals} {self.away}"
        return f"{self.home} vs {self.away} ({self.status})"


class Bet:
    def __init__(self, match, prediction, stake, odds):
        self.match = match
        self.prediction = prediction
        self.stake = stake
        self.odds = odds
        self.status = "pending"

    @property
    def potential_payout(self):
        return round(self.stake * self.odds, 2)

    def settle(self):
        if self.match.status != "finished":
            return "Match not finished yet"
        if self.match.result == self.prediction:
            self.status = "won"
            return f"WON! Payout: ${self.potential_payout}"
        self.status = "lost"
        return f"LOST. You lose ${self.stake}"


# Create a match and a bet
match = Match("Arsenal", "Chelsea")
bet = Bet(match, "HOME_WIN", 50, 2.1)

print(f"Match: {match}")
print(f"Bet: {bet.prediction} at {bet.odds} for ${bet.stake}")
print(f"Settle attempt: {bet.settle()}")

# Now set the score
match.set_score(3, 1)
print(f"\nFinal: {match}")
print(f"Result: {match.result}")
print(f"Settle: {bet.settle()}")

print()
print("✅ Done! Now try exercise.py")
