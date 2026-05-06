# ============================================================
# LESSON 08 — Modules (solution.py)
# ============================================================
# This shows what main.py should roughly look like.
# The actual classes live in separate files (see exercise instructions).
# ============================================================

# In a real project, these would be imports:
# from models.team import Team
# from models.bet import Bet
# from exceptions import InsufficientBalanceError

# For this solution file, we'll define inline:
class Team:
    def __init__(self, name, league):
        self.name = name
        self.league = league
    def __str__(self):
        return f"{self.name} ({self.league})"

class Match:
    def __init__(self, home, away):
        self.home = home
        self.away = away
        self.status = "upcoming"
    def __str__(self):
        return f"{self.home} vs {self.away}"

class Bet:
    def __init__(self, match, prediction, stake, odds):
        self.match = match
        self.prediction = prediction
        self.stake = stake
        self.odds = odds
    @property
    def payout(self):
        return self.stake * self.odds

if __name__ == "__main__":
    arsenal = Team("Arsenal", "Premier League")
    chelsea = Team("Chelsea", "Premier League")
    match = Match(arsenal, chelsea)
    bet = Bet(match, "HOME_WIN", 50, 2.1)

    print(f"Match: {match}")
    print(f"Bet: {bet.prediction} ${bet.stake} @ {bet.odds}")
    print(f"Potential payout: ${bet.payout}")
    print("\n🎉 Project structure works!")
