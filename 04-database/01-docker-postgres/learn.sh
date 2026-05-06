#!/bin/bash
# ============================================================
# LESSON: Docker + PostgreSQL
# ============================================================
# Run each command one by one in your terminal.
# Lines starting with # are comments — don't type those.
# ============================================================

# Step 1: Pull the PostgreSQL image (downloads it)
docker pull postgres:16

# Step 2: Start a PostgreSQL container
docker run -d   --name betengine-db   -e POSTGRES_USER=betengine   -e POSTGRES_PASSWORD=secret123   -e POSTGRES_DB=betengine   -p 5432:5432   postgres:16

# Step 3: Check it's running
docker ps

# Step 4: Connect to PostgreSQL inside the container
# This opens an interactive SQL prompt
docker exec -it betengine-db psql -U betengine

# Inside psql, try these commands:
#   SELECT version();        -- Check PostgreSQL version
#   \l                      -- List all databases
#   \dt                     -- List tables (empty for now)
#   \q                      -- Quit psql

# Step 5: Stop and remove when done (optional)
# docker stop betengine-db
# docker rm betengine-db
