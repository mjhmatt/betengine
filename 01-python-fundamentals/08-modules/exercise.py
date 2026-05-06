# ============================================================
# LESSON 08 — Modules (exercise.py)
# ============================================================

# This exercise is about structure, not a single file.
# TODO: Create this folder structure in your project:
#
# my_betengine/
# ├── main.py
# ├── models/
# │   ├── __init__.py
# │   ├── team.py      (Team class from lesson 06)
# │   └── bet.py       (Bet class from lesson 06)
# ├── utils/
# │   ├── __init__.py
# │   └── validation.py (validate_bet from lesson 07)
# └── exceptions.py     (custom exceptions from lesson 07)
#
# Then in main.py, import from each module and use them:
#
#   from models.team import Team
#   from models.bet import Bet
#   from utils.validation import validate_bet
#   from exceptions import BetError
#
# This is the pattern the real API will follow in Module 03+.

print("This exercise is about creating files and folders.")
print("See the README and the comments above for instructions.")
print("Once you can run main.py and it imports everything, you're done!")
