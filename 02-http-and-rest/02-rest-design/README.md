# Lesson 02 — REST API Design

## REST = Resources, Not Actions

REST designs URLs around **things** (nouns), not **actions** (verbs).

❌ Bad: `POST /createMatch`, `GET /getTeamById`
✅ Good: `POST /matches`, `GET /teams/{id}`

The HTTP method IS the verb. The URL IS the noun.

## Our BetEngine API Design

```
TEAMS
  GET    /api/v1/teams              List all teams
  GET    /api/v1/teams/{id}         Get one team
  POST   /api/v1/teams              Create team (admin)

MATCHES
  GET    /api/v1/matches            List matches (filter by ?status=)
  GET    /api/v1/matches/{id}       Get match details
  POST   /api/v1/matches            Create match (admin)
  PATCH  /api/v1/matches/{id}       Update score (admin)

MARKETS & ODDS
  GET    /api/v1/matches/{id}/markets    Get betting markets for a match

BETS
  POST   /api/v1/bets               Place a new bet
  GET    /api/v1/bets               List my bets
  GET    /api/v1/bets/{id}          Get bet details

AUTH
  POST   /api/v1/auth/register      Create account
  POST   /api/v1/auth/login         Get JWT token

USERS
  GET    /api/v1/users/me           My profile
  GET    /api/v1/users/me/stats     My betting stats
```

## Why /api/v1/?

- `/api` — separates API from a potential website
- `/v1` — versioning. If you change the API later, v1 still works

## Key Principles

1. **Use plural nouns:** `/teams` not `/team`
2. **Nest for relationships:** `/matches/{id}/markets`
3. **Use query params for filtering:** `/matches?status=live`
4. **Return consistent JSON shapes**

There's no code to run for this lesson — it's all design.

Next → [03 — JSON Deep Dive →](../03-json/)
