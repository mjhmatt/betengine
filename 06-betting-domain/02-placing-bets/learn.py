# Full bet placement flow with all validations
print("=" * 50)
print("Bet Placement Flow")
print("=" * 50)

class InsufficientFundsError(Exception): pass
class MatchNotAvailableError(Exception): pass
class InvalidBetError(Exception): pass

# Simulated data
users = {1: {"id": 1, "username": "punter1", "balance": 500.0}}
matches = {1: {"id": 1, "home": "Arsenal", "away": "Chelsea", "status": "upcoming"}}
markets = {1: {"id": 1, "match_id": 1, "type": "1X2", "is_active": True}}
selections = {
    1: {"id": 1, "market_id": 1, "name": "Home", "odds": 2.10},
    2: {"id": 2, "market_id": 1, "name": "Draw", "odds": 3.25},
}
bets = []

def place_bet(user_id, selection_id, stake):
    print(f"\n--- Placing bet: user={user_id}, selection={selection_id}, stake=${stake} ---")

    # Step 1: Validate selection exists
    selection = selections.get(selection_id)
    if not selection:
        raise InvalidBetError(f"Selection {selection_id} not found")
    print(f"  Selection: {selection['name']} @ {selection['odds']}")

    # Step 2: Validate market is active
    market = markets.get(selection["market_id"])
    if not market or not market["is_active"]:
        raise MatchNotAvailableError("Market is suspended")

    # Step 3: Validate match is upcoming
    match = matches.get(market["match_id"])
    if not match or match["status"] != "upcoming":
        raise MatchNotAvailableError(f"Match is {match['status']}")
    print(f"  Match: {match['home']} vs {match['away']} ({match['status']})")

    # Step 4: Validate stake
    if stake <= 0:
        raise InvalidBetError("Stake must be positive")
    if stake > 10000:
        raise InvalidBetError("Maximum stake is $10,000")

    # Step 5: Check user balance
    user = users.get(user_id)
    if not user:
        raise InvalidBetError("User not found")
    if user["balance"] < stake:
        raise InsufficientFundsError(
            f"Need ${stake}, have ${user['balance']}"
        )

    # Step 6: ATOMIC — deduct balance + create bet
    user["balance"] -= stake
    bet = {
        "id": len(bets) + 1,
        "user_id": user_id,
        "selection_id": selection_id,
        "stake": stake,
        "odds": selection["odds"],
        "potential_payout": round(stake * selection["odds"], 2),
        "status": "pending",
    }
    bets.append(bet)

    print(f"  ✅ Bet placed! Payout: ${bet['potential_payout']}")
    print(f"  Balance: ${user['balance']}")
    return bet

# Test cases
place_bet(1, 1, 50)     # Should succeed
place_bet(1, 2, 100)    # Should succeed

try:
    place_bet(1, 1, 99999)  # Insufficient funds
except InsufficientFundsError as e:
    print(f"  ❌ {e}")

print(f"\nAll bets: {bets}")
print(f"User balance: ${users[1]['balance']}")
