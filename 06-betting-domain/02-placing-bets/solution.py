# SOLUTION: Full bet placement

class BetError(Exception): pass
class InsufficientFundsError(BetError): pass
class MatchNotAvailableError(BetError): pass

users = {
    1: {"id": 1, "username": "punter1", "balance": 500.0},
    2: {"id": 2, "username": "highroller", "balance": 2000.0},
}

matches = {
    1: {"id": 1, "home": "Arsenal", "away": "Chelsea", "status": "upcoming"},
    2: {"id": 2, "home": "Liverpool", "away": "City", "status": "live"},
    3: {"id": 3, "home": "Spurs", "away": "West Ham", "status": "finished"},
}

selections = {
    1: {"id": 1, "match_id": 1, "name": "Home", "odds": 2.10, "active": True},
    2: {"id": 2, "match_id": 1, "name": "Draw", "odds": 3.25, "active": True},
    3: {"id": 3, "match_id": 2, "name": "Home", "odds": 1.80, "active": True},
    4: {"id": 4, "match_id": 3, "name": "Home", "odds": 2.00, "active": True},
}
bets = []

def place_bet(user_id, selection_id, stake):
    sel = selections.get(selection_id)
    if not sel: raise BetError("Selection not found")
    match = matches.get(sel["match_id"])
    if not match: raise BetError("Match not found")
    if match["status"] != "upcoming":
        raise MatchNotAvailableError(f"Match is {match['status']}")
    if not sel["active"]: raise MatchNotAvailableError("Market suspended")
    if stake <= 0 or stake > 10000: raise BetError("Invalid stake")
    user = users.get(user_id)
    if not user: raise BetError("User not found")
    if user["balance"] < stake:
        raise InsufficientFundsError(f"Need ${stake}, have ${user['balance']}")

    user["balance"] -= stake
    bet = {"id": len(bets)+1, "user_id": user_id, "selection_id": selection_id,
           "stake": stake, "odds": sel["odds"], "payout": round(stake * sel["odds"], 2),
           "status": "pending"}
    bets.append(bet)
    return bet

tests = [
    ("a) Valid bet", 1, 1, 50),
    ("b) Live match", 1, 3, 50),
    ("c) Finished match", 1, 4, 50),
    ("d) Over balance", 1, 1, 99999),
    ("e) Second valid", 1, 2, 100),
]

for label, uid, sid, stake in tests:
    try:
        bet = place_bet(uid, sid, stake)
        print(f"{label}: ✅ Bet #{bet['id']} placed, payout ${bet['payout']}")
    except BetError as e:
        print(f"{label}: ❌ {e}")

print(f"\nUser 1 balance: ${users[1]['balance']}")
print(f"Total bets: {len(bets)}")
