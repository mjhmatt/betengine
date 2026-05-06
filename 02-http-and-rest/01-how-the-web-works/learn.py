# ============================================================
# LESSON: How the Web Works (learn.py)
# ============================================================
# pip install requests  (if not already installed)
# ============================================================
import requests

print("=" * 50)
print("PART 1: Making a GET Request")
print("=" * 50)

# This calls a free public API
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

print(f"Status Code: {response.status_code}")      # 200
print(f"Content-Type: {response.headers.get('content-type')}")
print(f"Response body (JSON):")

data = response.json()  # Parse JSON into a Python dict
for key, value in data.items():
    val_str = str(value)[:60]
    print(f"  {key}: {val_str}")

print()
print("=" * 50)
print("PART 2: Making a POST Request")
print("=" * 50)

# POST = sending data TO the server
new_bet = {
    "match_id": 1,
    "prediction": "HOME_WIN",
    "stake": 50.0,
    "odds": 2.1
}

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_bet  # Automatically converts dict to JSON
)

print(f"Status Code: {response.status_code}")  # 201 Created
print(f"Response: {response.json()}")

print()
print("=" * 50)
print("PART 3: Query Parameters")
print("=" * 50)

# Query params filter results
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1, "_limit": 3}
)

print(f"URL called: {response.url}")
print(f"Got {len(response.json())} posts")

for post in response.json():
    print(f"  #{post['id']}: {post['title'][:50]}")

print()
print("✅ You've made real HTTP requests with Python!")
