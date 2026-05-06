# Lesson 03 — Control Flow (if / elif / else)

> **Time:** ~45 minutes

## Making Decisions

Programs need to make choices. "If the home team scored more, it's a home win."
That's control flow.

## if Statements

```python
home_goals = 3
away_goals = 1

if home_goals > away_goals:
    print("Home win!")
```

The **indented** line only runs if the condition is `True`. Indentation (4 spaces)
is how Python knows what's "inside" the if block.

## if / else

```python
if home_goals > away_goals:
    print("Home win!")
else:
    print("Not a home win")
```

## if / elif / else

`elif` means "else if" — check another condition:

```python
if home_goals > away_goals:
    result = "HOME_WIN"
elif away_goals > home_goals:
    result = "AWAY_WIN"
else:
    result = "DRAW"
```

Python checks top-to-bottom. The FIRST true condition wins, the rest are skipped.

## Comparison Operators

```
==   equal to           3 == 3    → True
!=   not equal to       3 != 5    → True
>    greater than       5 > 3     → True
<    less than          3 < 5     → True
>=   greater or equal   5 >= 5    → True
<=   less or equal      3 <= 5    → True
```

## Combining Conditions: and, or, not

```python
if home_goals > 0 and away_goals > 0:
    print("Both teams scored")

if home_goals == 0 or away_goals == 0:
    print("Clean sheet for someone")

if not is_finished:
    print("Match still in progress")
```

## Ternary (One-Line if)

```python
result = "HOME_WIN" if home_goals > away_goals else "NOT HOME_WIN"
```

---

Now run `learn.py`, then try `exercise.py`.

When done → [Next: Loops →](../04-loops/)
