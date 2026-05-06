# Lesson 01 — How the Web Works

## The Client-Server Model

Every time you visit a website or use an app:
1. Your device (**client**) sends a **request** to a computer somewhere (**server**)
2. The server processes the request
3. The server sends back a **response**

That's it. Every website, every app, every API — all requests and responses.

## HTTP Methods

| Method | Purpose | Example |
|--------|---------|---------|
| GET | Read/fetch data | Get list of matches |
| POST | Create new data | Place a new bet |
| PUT | Replace data entirely | Replace a match record |
| PATCH | Update part of data | Update the score |
| DELETE | Remove data | Cancel a bet |

## Status Codes

The server sends back a number telling you what happened:

| Code | Meaning | When |
|------|---------|------|
| 200 | OK | Request succeeded |
| 201 | Created | New resource created |
| 400 | Bad Request | You sent invalid data |
| 401 | Unauthorized | Not logged in |
| 403 | Forbidden | Logged in but not allowed |
| 404 | Not Found | Resource doesn't exist |
| 422 | Unprocessable | Validation failed |
| 500 | Server Error | Something broke on server |

## URLs (Endpoints)

```
https://api.betengine.com/api/v1/matches?status=live&limit=10
|____| |_________________| |_____________| |___________________|
 protocol     host              path          query parameters
```

Run `learn.py` to make real HTTP requests with Python.
