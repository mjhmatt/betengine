# Lesson 01 — pytest Fundamentals

> **Time:** ~45 minutes

## Why Test?

Tests prove your code works. When you change something, tests catch bugs
before your users do. Without tests, you're just hoping.

## Writing a Test

Any function that starts with `test_` is a test:

```python
# test_math.py
def test_addition():
    assert 2 + 2 == 4

def test_string():
    assert "arsenal".upper() == "ARSENAL"
```

Run with: `pytest test_math.py -v`

## assert

`assert` checks if something is True. If it's False, the test fails:

```python
assert calculate_payout(50, 2.0) == 100.0    # Pass
assert calculate_payout(50, 2.0) == 99.0     # FAIL!
```

## pytest Fixtures

Fixtures set up test data that multiple tests need:

```python
import pytest

@pytest.fixture
def sample_bet():
    return {"stake": 50, "odds": 2.1, "prediction": "HOME_WIN"}

def test_bet_payout(sample_bet):
    payout = sample_bet["stake"] * sample_bet["odds"]
    assert payout == 105.0
```
