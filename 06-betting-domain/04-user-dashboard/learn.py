print("=" * 50)
print("User Dashboard & Stats")
print("=" * 50)

bets = [
    {"id": 1, "stake": 50, "odds": 2.1, "payout": 105, "status": "won"},
    {"id": 2, "stake": 100, "odds": 3.25, "payout": 325, "status": "lost"},
    {"id": 3, "stake": 30, "odds": 2.1, "payout": 63, "status": "won"},
    {"id": 4, "stake": 40, "odds": 3.5, "payout": 140, "status": "lost"},
    {"id": 5, "stake": 25, "odds": 1.8, "payout": 45, "status": "won"},
    {"id": 6, "stake": 60, "odds": 2.0, "payout": 120, "status": "pending"},
]

def calculate_stats(bets):
    settled = [b for b in bets if b["status"] in ("won", "lost")]
    wins = [b for b in settled if b["status"] == "won"]
    losses = [b for b in settled if b["status"] == "lost"]
    pending = [b for b in bets if b["status"] == "pending"]

    total_staked = sum(b["stake"] for b in settled)
    total_won = sum(b["payout"] for b in wins)
    net = total_won - total_staked

    return {
        "total_bets": len(bets),
        "settled": len(settled),
        "pending": len(pending),
        "wins": len(wins),
        "losses": len(losses),
        "win_rate": f"{len(wins)/len(settled)*100:.1f}%" if settled else "N/A",
        "total_staked": total_staked,
        "total_returned": total_won,
        "net_profit": net,
        "roi": f"{net/total_staked*100:.1f}%" if total_staked else "N/A",
    }

stats = calculate_stats(bets)
print("\nYour Betting Stats:")
for key, val in stats.items():
    label = key.replace("_", " ").title()
    if isinstance(val, float): val = f"${val:.2f}"
    print(f"  {label:20s} {val}")
