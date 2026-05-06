# ============================================================
# LESSON: Test Coverage
# ============================================================
# Install: pip install pytest-cov
# Run: pytest --cov=. --cov-report=term-missing 07-testing/ -v
# ============================================================

print("""
Test Coverage — What to Know
=============================

Coverage tells you what percentage of your code is actually run by tests.

Run:
  pytest --cov=. --cov-report=term-missing tests/

Output looks like:
  Name                  Stmts   Miss  Cover   Missing
  ---------------------------------------------------
  services/bet.py          45      5    89%   34-38
  services/team.py         30      0   100%
  utils/security.py        20      8    60%   15-22

  TOTAL                    95     13    86%

What the numbers mean:
  - Stmts: total lines of code
  - Miss: lines not executed by any test
  - Cover: percentage covered
  - Missing: exact line numbers you haven't tested

Goal: 80%+ coverage on your service layer.

What to test (high value):
  ✅ Bet placement validation (edge cases!)
  ✅ Settlement logic (correct payouts!)
  ✅ Auth flows (register, login, token validation)
  ✅ Error handling (404s, 400s, 401s)

What NOT to test (low value):
  ❌ SQLAlchemy model definitions
  ❌ Pydantic model definitions
  ❌ Simple getters with no logic
  ❌ Third-party library code

HTML report (visual):
  pytest --cov=. --cov-report=html tests/
  open htmlcov/index.html
""")
