# ============================================================
# LESSON 08 — Modules & Imports (learn.py)
# ============================================================
# This lesson is about code organisation.
# Look at the file structure, then run this file.
# ============================================================

# --- Importing from Python's standard library ---
import math
from datetime import datetime, timedelta

# math module
print(f"Pi: {math.pi}")
print(f"Square root of 144: {math.sqrt(144)}")

# datetime module
now = datetime.now()
print(f"Right now: {now}")

kickoff = datetime(2026, 5, 10, 15, 0, 0)
print(f"Kickoff: {kickoff}")
print(f"Time until kickoff: {kickoff - now}")

# --- Importing from installed packages ---
# (these need pip install first)
# from fastapi import FastAPI   # We'll do this in Module 03

# --- The __name__ guard ---
# This code ONLY runs when you execute this file directly
# It does NOT run if someone imports from this file

def main():
    print("\n--- Main Program ---")
    print("This only runs when you execute learn.py directly")
    print("If someone did 'from learn import main', this wouldn't auto-run")

if __name__ == "__main__":
    main()
    print("\n✅ Module 01 complete! You know Python!")
    print("Next up: Module 02 — HTTP & REST")
