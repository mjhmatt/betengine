# Module 00 — Environment Setup

> **Time:** ~30 minutes
> **Goal:** Make sure Python, VS Code, and your terminal are working.

If you followed the setup in the main [README](../README.md), you should already have
Python and VS Code installed. This module just verifies everything works.

---

## What is a Terminal?

A terminal (also called "command line" or "shell") is a text-based way to talk to your
computer. Instead of clicking icons, you type commands. It looks scary at first, but
you'll get comfortable fast.

**How to open it:**
- **Mac:** Press `Cmd + Space`, type "Terminal", press Enter
- **Windows:** Press `Win + R`, type "cmd", press Enter (or use "Windows Terminal")
- **VS Code:** Press `` Ctrl + ` `` (backtick) to open the built-in terminal

---

## Verify Your Setup

Type each of these in your terminal. If any fail, go back to the main README setup.

```bash
# Check Python is installed
python3 --version

# Check pip (Python's package installer) works
pip --version

# Check git is installed
git --version

# Check Docker is running
docker --version
```

---

## Your First Python Command

You can run Python two ways:

### Way 1: Interactive mode (for quick experiments)

```bash
python3
```

This opens a `>>>` prompt. You're now inside Python. Type:

```python
>>> print("Hello, BetEngine!")
Hello, BetEngine!
>>> 2 + 2
4
>>> exit()
```

### Way 2: Running a file (this is how real code works)

```bash
python3 00-environment/hello.py
```

---

## Exercise

1. Open `hello.py` in VS Code
2. Read the comments (lines starting with `#`)
3. Run it: `python3 00-environment/hello.py`
4. Change the message to something else and run it again

Once that works, move on to [Module 01 →](../01-python-fundamentals/)
