# Lesson 04 — Alembic Migrations

> **Time:** ~45 minutes

## What Are Migrations?

Your database schema changes over time. You add columns, rename tables, create indexes.
**Migrations** are version-controlled scripts that evolve your schema step by step.

Without migrations: you'd have to manually run ALTER TABLE on every database. Nightmare.
With Alembic: you write a migration once, and it runs everywhere.

## Setup

```bash
pip install alembic
alembic init alembic     # Creates alembic/ folder and alembic.ini
```

## Key Files

```
alembic/
├── env.py              ← Configure: which models, which database
├── versions/           ← Migration files live here
│   └── 001_create_tables.py
└── alembic.ini         ← Database URL goes here
```

## Workflow

```bash
# 1. Change your models (add a column, new table, etc.)

# 2. Auto-generate a migration
alembic revision --autogenerate -m "add user table"

# 3. Review the generated file in alembic/versions/

# 4. Apply it
alembic upgrade head

# 5. Need to undo? Roll back
alembic downgrade -1
```

## Key Commands

```bash
alembic upgrade head        # Apply all migrations
alembic downgrade -1        # Undo last migration
alembic current             # Show current version
alembic history             # Show all migrations
```
