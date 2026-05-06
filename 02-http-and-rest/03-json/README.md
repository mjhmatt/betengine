# Lesson 03 — JSON Deep Dive

JSON (JavaScript Object Notation) is the standard data format for APIs.

## JSON ↔ Python Mapping

| JSON | Python |
|------|--------|
| `{"key": "value"}` | `dict` |
| `[1, 2, 3]` | `list` |
| `"text"` | `str` |
| `42` | `int` |
| `3.14` | `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

## Python's json Module

```python
import json

# Dict → JSON string
json_string = json.dumps(my_dict, indent=2)

# JSON string → Dict
my_dict = json.loads(json_string)

# Write to file
with open("data.json", "w") as f:
    json.dump(my_dict, f, indent=2)

# Read from file
with open("data.json") as f:
    my_dict = json.load(f)
```

Run `learn.py` then try the exercise.
