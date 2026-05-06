# ============================================================
# LESSON: pytest Basics — Run this with: pytest learn.py -v
# ============================================================

# --- Simple assertions ---

def test_addition():
    assert 2 + 2 == 4

def test_string_upper():
    assert "arsenal".upper() == "ARSENAL"

def test_list_contains():
    teams = ["Arsenal", "Chelsea", "Liverpool"]
    assert "Arsenal" in teams
    assert "Brighton" not in teams


# --- Testing our betting functions ---

def calculate_payout(stake, odds):
    return round(stake * odds, 2)

def get_match_result(home_goals, away_goals):
    if home_goals > away_goals: return "HOME_WIN"
    if away_goals > home_goals: return "AWAY_WIN"
    return "DRAW"

def test_payout_basic():
    assert calculate_payout(50, 2.0) == 100.0

def test_payout_decimal():
    assert calculate_payout(50, 2.15) == 107.5

def test_payout_zero_stake():
    assert calculate_payout(0, 2.0) == 0

def test_result_home_win():
    assert get_match_result(3, 1) == "HOME_WIN"

def test_result_away_win():
    assert get_match_result(0, 2) == "AWAY_WIN"

def test_result_draw():
    assert get_match_result(1, 1) == "DRAW"

def test_result_nil_nil():
    assert get_match_result(0, 0) == "DRAW"


# --- Using fixtures ---
import pytest

@pytest.fixture
def sample_user():
    return {"id": 1, "username": "punter1", "balance": 1000.0}

@pytest.fixture
def sample_bet():
    return {"stake": 50, "odds": 2.1, "prediction": "HOME_WIN", "status": "pending"}

def test_user_has_balance(sample_user):
    assert sample_user["balance"] > 0

def test_bet_is_pending(sample_bet):
    assert sample_bet["status"] == "pending"

def test_user_can_afford_bet(sample_user, sample_bet):
    assert sample_user["balance"] >= sample_bet["stake"]


# Run: pytest 07-testing/01-pytest-basics/learn.py -v
# You should see all tests PASS with green checkmarks
