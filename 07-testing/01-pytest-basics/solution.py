import pytest

def validate_stake(stake):
    if not isinstance(stake, (int, float)): raise TypeError("Stake must be a number")
    if stake <= 0: raise ValueError("Stake must be positive")
    if stake > 10000: raise ValueError("Stake exceeds maximum")
    return True

def calculate_profit(stake, odds, won):
    if won: return round(stake * odds - stake, 2)
    return -stake

def get_win_rate(bets):
    settled = [b for b in bets if b["status"] in ("won", "lost")]
    if not settled: return 0.0
    wins = sum(1 for b in settled if b["status"] == "won")
    return round(wins / len(settled) * 100, 1)

# TODO 1
def test_valid_stake():
    assert validate_stake(50) is True

def test_zero_stake():
    with pytest.raises(ValueError):
        validate_stake(0)

def test_negative_stake():
    with pytest.raises(ValueError):
        validate_stake(-10)

def test_over_max_stake():
    with pytest.raises(ValueError):
        validate_stake(50000)

def test_string_stake():
    with pytest.raises(TypeError):
        validate_stake("fifty")

# TODO 2
def test_profit_win():
    assert calculate_profit(50, 2.1, True) == 55.0

def test_profit_loss():
    assert calculate_profit(50, 2.1, False) == -50

def test_profit_evens():
    assert calculate_profit(100, 2.0, True) == 100.0

# TODO 3
def test_all_wins():
    bets = [{"status": "won"}, {"status": "won"}, {"status": "won"}]
    assert get_win_rate(bets) == 100.0

def test_all_losses():
    bets = [{"status": "lost"}, {"status": "lost"}, {"status": "lost"}]
    assert get_win_rate(bets) == 0.0

def test_mixed():
    bets = [{"status": "won"}, {"status": "won"}, {"status": "lost"}]
    assert get_win_rate(bets) == 66.7

def test_with_pending():
    bets = [{"status": "won"}, {"status": "pending"}, {"status": "lost"}]
    assert get_win_rate(bets) == 50.0

def test_empty():
    assert get_win_rate([]) == 0.0

# TODO 4
@pytest.fixture
def bet_history():
    return [
        {"id": 1, "stake": 50, "odds": 2.1, "status": "won"},
        {"id": 2, "stake": 100, "odds": 3.25, "status": "lost"},
        {"id": 3, "stake": 30, "odds": 2.0, "status": "won"},
        {"id": 4, "stake": 60, "odds": 1.5, "status": "pending"},
        {"id": 5, "stake": 25, "odds": 4.0, "status": "lost"},
    ]

def test_history_win_rate(bet_history):
    assert get_win_rate(bet_history) == 50.0

def test_history_has_pending(bet_history):
    pending = [b for b in bet_history if b["status"] == "pending"]
    assert len(pending) == 1
