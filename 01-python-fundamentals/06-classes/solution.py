# ============================================================
# LESSON 06 — Classes (solution.py)
# ============================================================

print("EXERCISE 1: User Class")
print("-" * 40)

class User:
    def __init__(self, username, email, balance=1000.0):
        self.username = username
        self.email = email
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Error: insufficient funds (have ${self.balance}, need ${amount})")
            return False
        self.balance -= amount
        return True

    @property
    def is_broke(self):
        return self.balance <= 0

    def __str__(self):
        return f"{self.username} (${self.balance})"

user = User("punter123", "punter@email.com")
print(user)
user.withdraw(200)
print(user)
user.withdraw(900)
print(f"Is broke: {user.is_broke}")

print()
print("EXERCISE 2: BettingSlip Class")
print("-" * 40)

class BettingSlip:
    def __init__(self, user):
        self.user = user
        self.bets = []

    def add_bet(self, prediction, stake, odds):
        if not self.user.withdraw(stake):
            return
        self.bets.append({
            "prediction": prediction,
            "stake": stake,
            "odds": odds,
        })

    @property
    def total_stake(self):
        return sum(b["stake"] for b in self.bets)

    @property
    def potential_total_payout(self):
        return sum(b["stake"] * b["odds"] for b in self.bets)

    def __str__(self):
        return f"BettingSlip: {len(self.bets)} bets, total stake: ${self.total_stake}"

user = User("punter123", "punter@email.com", balance=200.0)
slip = BettingSlip(user)
slip.add_bet("HOME_WIN", 50, 2.1)
slip.add_bet("DRAW", 30, 3.5)
print(slip)
print(f"Total stake: ${slip.total_stake}")
print(f"Potential payout: ${slip.potential_total_payout}")
print(f"User balance: ${user.balance}")
