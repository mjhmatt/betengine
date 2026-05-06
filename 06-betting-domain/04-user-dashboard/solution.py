bets = [
    {"id": 1, "stake": 50, "odds": 2.1, "status": "won"},
    {"id": 2, "stake": 100, "odds": 3.25, "status": "lost"},
    {"id": 3, "stake": 30, "odds": 2.1, "status": "won"},
    {"id": 4, "stake": 40, "odds": 3.5, "status": "lost"},
    {"id": 5, "stake": 25, "odds": 1.8, "status": "won"},
    {"id": 6, "stake": 60, "odds": 2.0, "status": "pending"},
    {"id": 7, "stake": 75, "odds": 4.0, "status": "won"},
    {"id": 8, "stake": 20, "odds": 2.5, "status": "lost"},
]

def calculate_stats(bets):
    settled = [b for b in bets if b["status"] in ("won", "lost")]
    wins = [b for b in settled if b["status"] == "won"]
    total_staked = sum(b["stake"] for b in settled)
    total_returned = sum(b["stake"] * b["odds"] for b in wins)
    net = total_returned - total_staked
    return {
        "total_bets": len(bets), "wins": len(wins), "losses": len(settled) - len(wins),
        "pending": len(bets) - len(settled),
        "win_rate": f"{len(wins)/len(settled)*100:.1f}%",
        "total_staked": f"${total_staked:.2f}", "net_profit": f"${net:.2f}",
        "roi": f"{net/total_staked*100:.1f}%",
    }

def filter_bets(bets, status=None, min_stake=None, max_stake=None):
    result = bets
    if status: result = [b for b in result if b["status"] == status]
    if min_stake: result = [b for b in result if b["stake"] >= min_stake]
    if max_stake: result = [b for b in result if b["stake"] <= max_stake]
    return result

def longest_winning_streak(bets):
    settled = [b for b in bets if b["status"] in ("won", "lost")]
    max_streak = current = 0
    for b in settled:
        if b["status"] == "won":
            current += 1
            max_streak = max(max_streak, current)
        else:
            current = 0
    return max_streak

def best_bet(bets):
    wins = [b for b in bets if b["status"] == "won"]
    if not wins: return None
    return max(wins, key=lambda b: b["stake"] * b["odds"] - b["stake"])

stats = calculate_stats(bets)
print("Stats:", stats)
print(f"Won bets: {filter_bets(bets, status='won')}")
print(f"High rollers: {filter_bets(bets, min_stake=50)}")
print(f"Longest winning streak: {longest_winning_streak(bets)}")
best = best_bet(bets)
print(f"Best bet: #{best['id']} profit ${best['stake'] * best['odds'] - best['stake']:.2f}")
