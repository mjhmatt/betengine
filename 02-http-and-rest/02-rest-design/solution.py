print("""
BetEngine API Design
=====================

TEAMS
  GET    /api/v1/teams              → List teams (filter: ?league=)
  GET    /api/v1/teams/{id}         → Get one team
  POST   /api/v1/teams              → Create team (admin)
  PATCH  /api/v1/teams/{id}         → Update team (admin)
  DELETE /api/v1/teams/{id}         → Delete team (admin)

MATCHES
  GET    /api/v1/matches            → List matches (?status=upcoming&date=)
  GET    /api/v1/matches/{id}       → Get match with markets
  POST   /api/v1/matches            → Create match (admin)
  PATCH  /api/v1/matches/{id}       → Update score/status (admin)

MARKETS
  GET    /api/v1/matches/{id}/markets   → Get all betting markets for a match
  POST   /api/v1/matches/{id}/markets   → Create market (admin)

BETS
  POST   /api/v1/bets               → Place a bet (auth required)
  GET    /api/v1/bets               → List my bets (?status=)
  GET    /api/v1/bets/{id}          → Get bet details

AUTH
  POST   /api/v1/auth/register      → Create account
  POST   /api/v1/auth/login         → Get JWT token

USERS
  GET    /api/v1/users/me           → My profile
  GET    /api/v1/users/me/stats     → My betting stats
  PATCH  /api/v1/users/me           → Update profile
""")
