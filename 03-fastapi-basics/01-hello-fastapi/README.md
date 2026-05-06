# Lesson 01 — Hello FastAPI

## What is FastAPI?

FastAPI is a modern Python web framework for building APIs. It's:
- **Fast** to run (high performance)
- **Fast** to code (minimal boilerplate)
- **Auto-documenting** (generates interactive docs)

## Your First API

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, BetEngine!"}
```

That's a complete API. Let's break it down:

1. `FastAPI()` — creates an application instance
2. `@app.get("/")` — a **decorator** that says "when someone sends a GET request to /, run this function"
3. The function returns a dict — FastAPI auto-converts it to JSON

## Running It

```bash
uvicorn main:app --reload
```

- `main` — the filename (main.py)
- `app` — the variable name of your FastAPI instance
- `--reload` — auto-restart when you save changes

## Interactive Docs

Once running, visit:
- **http://localhost:8000/docs** — Swagger UI (interactive!)
- **http://localhost:8000/redoc** — Alternative docs

You can test every endpoint directly in the browser!
