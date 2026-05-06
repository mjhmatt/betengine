print("""
Docker Compose — Running Multiple Containers
===============================================

docker-compose.yml defines your entire stack:
  - PostgreSQL database
  - Your API
  - (Later: Redis, Celery workers, etc.)

ONE COMMAND starts everything:
  docker compose up --build

Key concepts in the docker-compose.yml:

services:
  db:                              # The database
    image: postgres:16             # Use official Postgres image
    environment:                   # Set DB credentials
    volumes:                       # Persist data across restarts
    healthcheck:                   # Wait until DB is ready

  api:                             # Your API
    build: .                       # Build from Dockerfile
    ports: ["8000:8000"]           # Map port
    environment:                   # DB URL, JWT secret, etc.
    depends_on:                    # Start DB first
      db:
        condition: service_healthy # Wait for healthcheck

volumes:
  postgres_data:                   # Named volume for DB data


Essential commands:
  docker compose up --build        # Start everything (rebuild)
  docker compose up -d             # Start in background
  docker compose down              # Stop everything
  docker compose down -v           # Stop + delete data
  docker compose logs api          # See API logs
  docker compose exec api bash     # Shell into API container
  docker compose exec db psql -U betengine  # SQL prompt
""")
