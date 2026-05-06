# Lesson 07 — Error Handling

> **Time:** ~30 minutes

## Why Errors Happen

Things go wrong. Users send bad data. Networks fail. Files go missing.
Python crashes with an **exception** — your job is to handle it gracefully.

## try / except

```python
try:
    result = 10 / 0       # This will crash
except ZeroDivisionError:
    print("Can't divide by zero!")
```

## Common Exception Types

- `ValueError` — wrong value ("abc" can't become a number)
- `TypeError` — wrong type (can't add string + int)
- `KeyError` — dict key doesn't exist
- `IndexError` — list index out of range
- `ZeroDivisionError` — division by zero

## Raising Your Own Exceptions

```python
def place_bet(stake):
    if stake <= 0:
        raise ValueError("Stake must be positive")
    # ... rest of logic
```

## Custom Exceptions

```python
class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(f"Need ${amount}, have ${balance}")
    return balance - amount
```

When done → [Next: Modules →](../08-modules/)
