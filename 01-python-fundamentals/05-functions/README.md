# Lesson 05 — Functions

> **Time:** ~60 minutes

## What is a Function?

A function is a reusable block of code with a name. Instead of copying the same
code everywhere, you write it once and call it by name.

```python
def calculate_payout(stake, odds):
    return stake * odds

# Now use it anywhere:
result = calculate_payout(50, 2.1)    # 105.0
result2 = calculate_payout(100, 1.5)  # 150.0
```

## Anatomy of a Function

```python
def function_name(parameter1, parameter2):
    """Docstring: explains what the function does."""
    # Body: the code that runs
    result = parameter1 + parameter2
    return result    # Send back a value
```

- `def` — keyword that starts a function
- **Name** — lowercase_snake_case
- **Parameters** — inputs the function needs (in parentheses)
- **Docstring** — optional description in triple quotes
- **Body** — indented code
- `return` — sends a value back to the caller

## Default Parameters

```python
def calculate_payout(stake, odds, bet_type="single"):
    if bet_type == "single":
        return stake * odds
    return 0

# Can call without specifying bet_type:
calculate_payout(50, 2.1)                      # uses "single"
calculate_payout(50, 2.1, bet_type="double")   # overrides
```

## Type Hints (Optional but Recommended)

```python
def calculate_payout(stake: float, odds: float) -> float:
    return stake * odds
```

These are just hints for readability — Python doesn't enforce them.

## Returning Multiple Values

```python
def analyse_match(home_goals, away_goals):
    total = home_goals + away_goals
    result = "HOME_WIN" if home_goals > away_goals else "DRAW" if home_goals == away_goals else "AWAY_WIN"
    return result, total

result, total = analyse_match(3, 1)
```

When done → [Next: Classes →](../06-classes/)
