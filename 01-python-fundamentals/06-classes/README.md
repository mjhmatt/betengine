# Lesson 06 — Classes & Objects

> **Time:** ~60 minutes

## What is a Class?

A class is a **blueprint** for creating objects. Think of it like a form template:

- The **class** is the blank form (defines the fields)
- An **object** is a filled-in form (has actual data)

```python
class Team:
    def __init__(self, name, league):
        self.name = name
        self.league = league

arsenal = Team("Arsenal", "Premier League")
chelsea = Team("Chelsea", "Premier League")
```

## \__init__ — The Constructor

`__init__` is a special method that runs when you create an object. It sets up
the initial data. `self` refers to the object being created.

## Methods — Functions Inside Classes

```python
class Team:
    def __init__(self, name):
        self.name = name
        self.wins = 0

    def record_win(self):
        self.wins += 1

    def summary(self):
        return f"{self.name}: {self.wins} wins"
```

## @property — Computed Attributes

```python
class Bet:
    def __init__(self, stake, odds):
        self.stake = stake
        self.odds = odds

    @property
    def potential_payout(self):
        return self.stake * self.odds
```

## \__str__ — How Your Object Prints

```python
class Match:
    def __init__(self, home, away):
        self.home = home
        self.away = away

    def __str__(self):
        return f"{self.home} vs {self.away}"

m = Match("Arsenal", "Chelsea")
print(m)  # "Arsenal vs Chelsea"
```

When done → [Next: Error Handling →](../07-errors/)
