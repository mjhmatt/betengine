# ============================================================
# EXERCISE: Docker + PostgreSQL
# ============================================================
# This exercise is mostly terminal commands. Run them yourself.
# This Python file verifies your setup is working.
# ============================================================
# PREREQUISITE: Complete learn.sh first!
# ============================================================

print("Docker + PostgreSQL Exercise")
print("=" * 50)
print()
print("Step 1: Start PostgreSQL in Docker")
print("  Run this in your terminal:")
print()
print("  docker run -d \\")
print("    --name betengine-db \\")
print("    -e POSTGRES_USER=betengine \\")
print("    -e POSTGRES_PASSWORD=secret123 \\")
print("    -e POSTGRES_DB=betengine \\")
print("    -p 5432:5432 \\")
print("    postgres:16")
print()
print("Step 2: Verify it's running")
print("  docker ps")
print("  (You should see betengine-db in the list)")
print()
print("Step 3: Connect to it")
print("  docker exec -it betengine-db psql -U betengine")
print()
print("Step 4: Inside psql, run:")
print("  SELECT version();")
print("  CREATE TABLE test (id SERIAL PRIMARY KEY, name TEXT);")
print("  INSERT INTO test (name) VALUES ('hello docker');")
print("  SELECT * FROM test;")
print("  DROP TABLE test;")
print("  \\q")
print()
print("Step 5: Now verify with Python (requires psycopg2):")
print("  pip install psycopg2-binary")
print()

try:
    import psycopg2
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="betengine",
        user="betengine",
        password="secret123",
    )
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()[0]
    print(f"✅ Connected to PostgreSQL!")
    print(f"   Version: {version[:50]}...")
    conn.close()
except ImportError:
    print("❌ psycopg2 not installed. Run: pip install psycopg2-binary")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("   Make sure the Docker container is running: docker ps")
