# Lesson 04 — Loops & Comprehensions

> **Time:** ~45 minutes

## for Loops

Repeat an action for each item in a sequence:

```python
teams = ["Arsenal", "Chelsea", "Liverpool"]

for team in teams:
    print(f"Team: {team}")
```

`team` is a temporary variable that takes each value in turn. You can name it anything.

## range() — Looping a Specific Number of Times

```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)
```

## while Loops

Repeat while a condition is true:

```python
balance = 100
while balance > 0:
    balance -= 10
    print(f"Balance: ${balance}")
```

**Danger:** If the condition never becomes False, the loop runs forever!

## break and continue

```python
for team in teams:
    if team == "Chelsea":
        continue      # Skip this iteration
    print(team)       # Prints Arsenal, Liverpool (not Chelsea)

for team in teams:
    if team == "Chelsea":
        break         # Stop the whole loop
    print(team)       # Only prints Arsenal
```

## enumerate() — Get Index + Value

```python
for i, team in enumerate(teams):
    print(f"{i+1}. {team}")
# 1. Arsenal
# 2. Chelsea
# 3. Liverpool
```

## List Comprehensions (Power Move)

A compact way to create a new list by transforming or filtering another:

```python
# Long way:
upper_teams = []
for team in teams:
    upper_teams.append(team.upper())

# Comprehension (one line):
upper_teams = [team.upper() for team in teams]

# With a filter:
long_names = [t for t in teams if len(t) > 7]
```

When done → [Next: Functions →](../05-functions/)
