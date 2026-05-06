# Lesson 01 — Docker + PostgreSQL

> **Time:** ~45 minutes

## What is Docker?

Docker lets you run software in **containers** — lightweight, isolated environments.
Instead of installing PostgreSQL directly on your computer (messy, version conflicts),
you run it in a container. One command, works everywhere, easy to delete.

## Key Concepts

- **Image:** A blueprint/recipe (like a class). `postgres:16` is an image.
- **Container:** A running instance (like an object). You create containers from images.
- **Volume:** Persistent storage. Without it, data disappears when the container stops.
- **Port mapping:** `-p 5432:5432` connects your computer's port to the container's port.

## Essential Commands

```bash
docker pull postgres:16             # Download the image
docker run -d --name mydb postgres  # Start a container
docker ps                           # List running containers
docker logs mydb                    # See container output
docker exec -it mydb psql -U user   # Run a command inside the container
docker stop mydb                    # Stop the container
docker rm mydb                      # Delete the container
docker volume ls                    # List persistent storage
```

## The `-d` flag means "detached" — runs in the background.
## The `-it` flags mean "interactive terminal" — gives you a prompt.

Follow `learn.sh` line by line, then do the exercise.
