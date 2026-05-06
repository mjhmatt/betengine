# Lesson 08 — Modules & Project Structure

> **Time:** ~30 minutes

## What is a Module?

Any `.py` file is a module. You can import code from one file into another.

```python
# utils.py
def calculate_payout(stake, odds):
    return stake * odds

# main.py
from utils import calculate_payout
print(calculate_payout(50, 2.1))
```

## Packages

A folder with an `__init__.py` file becomes a **package** (importable folder):

```
betengine/
├── __init__.py
├── models/
│   ├── __init__.py
│   ├── team.py
│   └── bet.py
└── utils/
    ├── __init__.py
    └── odds.py
```

## Import Styles

```python
import math                        # Import whole module
from math import sqrt              # Import specific thing
from betengine.models.team import Team  # From nested package
import numpy as np                 # Alias
```

## The __name__ Guard

```python
if __name__ == "__main__":
    # Only runs when this file is executed directly
    # NOT when imported
    main()
```

---

🎉 **Congratulations!** You've completed Python Fundamentals!

Next → [Module 02: HTTP & REST →](../../02-http-and-rest/)
