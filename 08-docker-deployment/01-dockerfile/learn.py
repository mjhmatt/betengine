print("""
Dockerfile Explained Line by Line
===================================

# Stage 1: Install dependencies in a builder image
FROM python:3.12-slim AS builder
# ↑ Use the slim Python image (smaller than full)

WORKDIR /app
# ↑ All commands run inside /app

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt
# ↑ Install packages into /install (not system-wide)
# ↑ --no-cache-dir saves space

# Stage 2: Production image (clean, small)
FROM python:3.12-slim
WORKDIR /app

COPY --from=builder /install /usr/local
# ↑ Copy ONLY the installed packages (not the build tools)

COPY . .
# ↑ Copy your application code

RUN useradd -m appuser
USER appuser
# ↑ Don't run as root (security)

EXPOSE 8000
# ↑ Document which port the app uses

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
# ↑ The command that starts when the container runs


Build & Run:
  docker build -t betengine-api .
  docker run -p 8000:8000 betengine-api
  Visit: http://localhost:8000/docs

Why multi-stage?
  - Builder stage has pip and build tools (~400MB)
  - Production stage only has Python + your packages (~150MB)
  - Final image is much smaller and more secure
""")
