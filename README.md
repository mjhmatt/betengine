# 🏟️ BetEngine — Build a Football Betting API from Scratch

A hands-on Python course disguised as a project. You'll build a real football betting
API step-by-step, starting from absolute zero.

**No prior Python experience required.** Every concept is explained, every line of code
has a purpose, and you'll type it all yourself.

---

## What You'll Build

By the end of this course, you'll have a fully working football betting API that can:

- Register and authenticate users (JWT tokens)
- List football teams and upcoming matches
- Display betting markets with live odds
- Accept and validate bet placements
- Settle matches and pay out winners
- Run entirely in Docker with one command

---

## Tech Stack

| Tool           | What It Does                        |
|----------------|-------------------------------------|
| Python 3.12    | The programming language            |
| FastAPI        | Web framework (builds the API)      |
| PostgreSQL 16  | Database (stores all the data)      |
| SQLAlchemy     | ORM (talks to the database)         |
| Alembic        | Migrations (evolves your DB schema) |
| Docker         | Containers (packages everything)    |
| JWT + bcrypt   | Authentication (login system)       |
| pytest         | Testing (proves your code works)    |

---

## How This Course Works

Each module is a numbered folder (`00-environment`, `01-python-fundamentals`, etc.).
Inside each module are numbered lessons. Inside each lesson you'll find:

```
01-variables/
├── README.md      ← Read this first. It teaches the concept.
├── learn.py       ← Run this. It demonstrates everything with comments.
├── exercise.py    ← Try this yourself. Has TODO markers for you to fill in.
└── solution.py    ← Check your work. Don't peek until you've tried!
```

### The Rules

1. **Go in order.** Module 0, then 1, then 2. Don't skip.
2. **Type everything yourself.** Don't copy-paste. Your fingers need to learn.
3. **Run every file.** `python learn.py` — see what happens. Change things. Break it.
4. **Try the exercise BEFORE looking at the solution.** Struggling is learning.
5. **If you're stuck for more than 15 minutes,** look at the solution, understand it, then close it and do it again from memory.

---

## Setup (Do This First)

### Step 1: Install Python 3.12

**Mac:**
```bash
# Install Homebrew first if you don't have it:
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Then install Python:
brew install python@3.12
```

**Windows:**
1. Go to https://www.python.org/downloads/
2. Download Python 3.12
3. **IMPORTANT:** Check the box "Add Python to PATH" during installation
4. Click "Install Now"

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip
```

**Verify it worked:**
```bash
python3 --version
# Should print: Python 3.12.x
```

> **Note:** On Windows, use `python` instead of `python3` for all commands.

### Step 2: Install VS Code

1. Go to https://code.visualstudio.com/
2. Download and install for your OS
3. Open VS Code, go to Extensions (Ctrl+Shift+X) and install:
   - **Python** (by Microsoft)
   - **Pylance** (by Microsoft)
   - **Docker** (by Microsoft)

### Step 3: Install Docker Desktop

1. Go to https://www.docker.com/products/docker-desktop/
2. Download and install for your OS
3. Open Docker Desktop and let it start up

### Step 4: Install Git

**Mac:** `brew install git`
**Windows:** Download from https://git-scm.com/downloads
**Linux:** `sudo apt install git`

### Step 5: Set Up This Project

```bash
# Navigate to where you want the project (e.g., your home folder)
cd ~

# If you downloaded this as a zip, unzip it and enter the folder:
cd betengine-course

# Create a virtual environment (an isolated Python workspace)
python3 -m venv .venv

# Activate it:
# Mac/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Your terminal prompt should now show (.venv) at the start
# This means you're "inside" the virtual environment

# Install course dependencies:
pip install -r requirements.txt
```

### You're Ready!

Open the `00-environment/` folder and read its `README.md` to begin.

---

## Course Map

| # | Module | What You'll Learn | Hours |
|---|--------|-------------------|-------|
| 00 | [Environment](./00-environment/) | Install tools, terminal basics, your first Python line | ~2h |
| 01 | [Python Fundamentals](./01-python-fundamentals/) | Variables, lists, dicts, functions, classes — the whole language | ~8h |
| 02 | [HTTP & REST](./02-http-and-rest/) | How the web works, API design, JSON | ~3h |
| 03 | [FastAPI Basics](./03-fastapi-basics/) | Build your first API endpoints with routing | ~6h |
| 04 | [Database](./04-database/) | PostgreSQL, Docker, SQLAlchemy ORM, migrations | ~5h |
| 05 | [Authentication](./05-authentication/) | User registration, login, JWT, protected routes | ~5h |
| 06 | [Betting Domain](./06-betting-domain/) | Odds, markets, bet placement, settlement | ~7h |
| 07 | [Testing](./07-testing/) | pytest, API testing, coverage | ~4h |
| 08 | [Docker Deployment](./08-docker-deployment/) | Dockerfile, Compose, production config | ~5h |
| 09 | [Bonus](./09-bonus/) | WebSockets, background tasks | ~6h |

**Total: ~51 hours** (at a comfortable pace with exercises)

---

## Getting Help

Stuck? That's normal. Here's what to do:

1. Read the error message carefully — Python errors usually tell you exactly what's wrong
2. Re-read the README for that lesson
3. Check the solution file
4. Ask Claude (that's me!) — paste your error and I'll explain it

Good luck. Let's build something real. ⚽
