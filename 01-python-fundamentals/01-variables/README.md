# Lesson 01 — Variables & Types

> **Time:** ~45 minutes

## What is a Variable?

A variable is a **name** you give to a piece of data so you can use it later.

Think of it like a labelled box. You put something in the box, stick a label on it,
and later you can find it by the label.

```python
team_name = "Arsenal"
```

Here's what just happened:
- `team_name` is the **label** (variable name)
- `=` means **"store this value"** (not "equals" like in maths)
- `"Arsenal"` is the **value** (the thing stored in the box)

From now on, anywhere you write `team_name`, Python replaces it with `"Arsenal"`.

---

## The Basic Data Types

Python has a few fundamental types of data. Think of them as different kinds of boxes:

### 1. Strings (`str`) — Text

Anything wrapped in quotes. Single `'` or double `"` — both work.

```python
home_team = "Arsenal"
away_team = 'Chelsea'
league = "Premier League"
```

### 2. Integers (`int`) — Whole numbers

No decimal point. Used for things like goals, IDs, counts.

```python
home_goals = 3
away_goals = 1
match_id = 42
```

### 3. Floats (`float`) — Decimal numbers

Numbers with a decimal point. Used for money, odds, percentages.

```python
odds = 2.15
stake = 50.0
balance = 1000.50
```

### 4. Booleans (`bool`) — True or False

Only two possible values. Used for yes/no questions.

```python
is_finished = True
is_live = False
```

Note: `True` and `False` are capitalised in Python. `true` won't work.

### 5. None — "Nothing"

A special value meaning "no value" or "not set yet".

```python
result = None  # The match hasn't been played yet
```

---

## Naming Rules

Variable names in Python:
- **Can** contain letters, numbers, and underscores: `team_name`, `goals_2nd_half`
- **Cannot** start with a number: `2nd_half` ❌
- **Cannot** contain spaces: `team name` ❌ → use `team_name` ✅
- **Are case-sensitive:** `Score` and `score` are different variables
- **Convention:** Use `snake_case` (lowercase with underscores): `home_team_goals`

---

## Checking the Type

If you ever want to know what type a variable is, use `type()`:

```python
odds = 2.15
print(type(odds))   # <class 'float'>

team = "Arsenal"
print(type(team))   # <class 'str'>
```

---

## Arithmetic (Maths with Numbers)

```python
# Basic maths
total_goals = 3 + 1          # 4 (addition)
goal_difference = 3 - 1      # 2 (subtraction)
payout = 50 * 2.15           # 107.5 (multiplication)
split = 100 / 3              # 33.333... (division)
whole_part = 100 // 3        # 33 (integer division — no decimals)
remainder = 100 % 3          # 1 (modulo — what's left over)
squared = 3 ** 2             # 9 (power/exponent)
```

---

## String Formatting (f-strings)

This is how you put variables inside text. Put an `f` before the opening quote,
then use `{curly_braces}` around variable names:

```python
home = "Arsenal"
away = "Chelsea"
score_h = 3
score_a = 1

# f-string — the f before the quote is important!
print(f"{home} {score_h} - {score_a} {away}")
# Output: Arsenal 3 - 1 Chelsea

# You can even do maths inside the braces:
stake = 50
odds = 2.15
print(f"Potential payout: ${stake * odds}")
# Output: Potential payout: $107.5
```

---

## Changing Variables

Variables can be reassigned. The old value is thrown away.

```python
score = 0
print(score)   # 0

score = 1
print(score)   # 1

score = score + 1   # Take the current value (1), add 1, store it back
print(score)        # 2

# Shorthand for the above:
score += 1     # Same as: score = score + 1
print(score)   # 3
```

---

## Now Run the Examples

```bash
python3 01-python-fundamentals/01-variables/learn.py
```

Then try the exercise:

```bash
python3 01-python-fundamentals/01-variables/exercise.py
```

When done → [Next: Collections →](../02-collections/)
