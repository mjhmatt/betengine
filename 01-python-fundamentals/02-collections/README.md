# Lesson 02 — Collections

> **Time:** ~60 minutes

## The Problem

One variable stores one thing. But what if you need to store 20 teams? Or a match
with 10 different pieces of information? You need **collections** — containers that
hold multiple values.

---

## Lists — Ordered Sequences

A list is an ordered collection of items. Use square brackets `[]`.

```python
teams = ["Arsenal", "Chelsea", "Liverpool", "Man City"]
```

**Accessing items** — Lists are numbered starting from 0 (not 1!):

```python
teams[0]    # "Arsenal"   (first item)
teams[1]    # "Chelsea"   (second item)
teams[-1]   # "Man City"  (last item)
teams[-2]   # "Liverpool" (second to last)
```

**Modifying lists:**

```python
teams.append("Spurs")        # Add to the end
teams.insert(0, "Brighton")  # Insert at position 0
teams.remove("Chelsea")      # Remove by value
popped = teams.pop()         # Remove and return last item
teams[0] = "Newcastle"       # Replace item at index 0
```

**Useful operations:**

```python
len(teams)              # How many items
"Arsenal" in teams      # True/False — is it in the list?
teams.sort()            # Sort alphabetically (modifies the list)
sorted(teams)           # Returns a NEW sorted list
```

**Slicing** — get a portion of a list:

```python
teams[1:3]    # Items at index 1 and 2 (NOT 3)
teams[:2]     # First 2 items
teams[2:]     # Everything from index 2 onward
```

---

## Dictionaries — Key-Value Pairs

A dictionary maps **keys** to **values**. Like a real dictionary maps words to
definitions. Use curly braces `{}`.

```python
match = {
    "home": "Arsenal",
    "away": "Chelsea",
    "home_goals": 3,
    "away_goals": 1,
    "status": "finished"
}
```

**Accessing values** — use the key:

```python
match["home"]          # "Arsenal"
match["home_goals"]    # 3
match.get("referee")   # None (doesn't crash if key missing)
match.get("referee", "Unknown")  # "Unknown" (default value)
```

**Modifying:**

```python
match["referee"] = "Michael Oliver"   # Add new key
match["home_goals"] = 4              # Update existing key
del match["status"]                   # Delete a key
```

**Looping through a dict:**

```python
for key in match:
    print(f"{key}: {match[key]}")

# Or more Pythonic:
for key, value in match.items():
    print(f"{key}: {value}")
```

---

## Lists of Dictionaries (The Most Important Pattern!)

This is how real data looks. A database table is basically a list of dictionaries.

```python
matches = [
    {"home": "Arsenal",   "away": "Chelsea",   "score": "3-1"},
    {"home": "Liverpool", "away": "Man City",   "score": "1-2"},
    {"home": "Spurs",     "away": "West Ham",   "score": "0-0"},
]

# Access the second match's home team:
matches[1]["home"]    # "Liverpool"
```

---

## Tuples — Immutable Sequences

Like lists, but you **can't change them** after creation. Use parentheses `()`.

```python
score = (3, 1)     # A tuple
score[0]           # 3
score[1]           # 1
# score[0] = 4     # ❌ ERROR — tuples can't be modified
```

Use tuples when data shouldn't change (like a final score).

---

## Sets — Unique Items

A collection with **no duplicates**. Useful for checking membership.

```python
leagues = {"Premier League", "La Liga", "Premier League", "Serie A"}
print(leagues)   # {'Premier League', 'La Liga', 'Serie A'} — duplicate removed
```

---

Now run `learn.py`, then try `exercise.py`.

When done → [Next: Control Flow →](../03-control-flow/)
