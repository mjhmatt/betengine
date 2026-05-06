import requests

print("TODO 1:")
resp = requests.get("https://jsonplaceholder.typicode.com/users")
users = resp.json()
print(f"Total users: {len(users)}")

print("\nTODO 2:")
resp = requests.get("https://jsonplaceholder.typicode.com/users/1")
user = resp.json()
print(f"Name: {user['name']}")
print(f"Email: {user['email']}")

print("\nTODO 3:")
resp = requests.post("https://jsonplaceholder.typicode.com/posts", json={
    "title": "Arsenal win the league",
    "body": "A famous victory at the Emirates",
    "userId": 1
})
print(f"Status: {resp.status_code}")
print(f"Created post ID: {resp.json()['id']}")
