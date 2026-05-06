# ============================================================
# LESSON: WebSockets for Live Odds
# ============================================================
# Run:  uvicorn learn:app --reload
# Test: Open http://localhost:8000 in your browser
# ============================================================

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import json, asyncio, random

app = FastAPI(title="BetEngine Live Odds")

# --- Simple HTML client to test WebSockets ---
html = """
<!DOCTYPE html>
<html><head><title>Live Odds</title></head>
<body>
<h2>Live Odds Feed</h2>
<div id="odds" style="font-family:monospace; font-size:18px;"></div>
<script>
const ws = new WebSocket("ws://localhost:8000/ws/odds");
ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    document.getElementById("odds").innerHTML =
        `<p>Home: <b>${data.home}</b> | Draw: <b>${data.draw}</b> | Away: <b>${data.away}</b></p>
         <p style="color:gray">Updated: ${data.timestamp}</p>`;
};
ws.onclose = () => { document.getElementById("odds").innerHTML += "<p>Connection closed</p>"; };
</script></body></html>
"""

@app.get("/")
def get():
    return HTMLResponse(html)

@app.websocket("/ws/odds")
async def odds_feed(websocket: WebSocket):
    await websocket.accept()
    print("Client connected!")
    try:
        while True:
            # Simulate odds movement
            odds = {
                "home": round(random.uniform(1.5, 3.5), 2),
                "draw": round(random.uniform(2.5, 4.0), 2),
                "away": round(random.uniform(2.0, 5.0), 2),
                "timestamp": str(asyncio.get_event_loop().time()),
            }
            await websocket.send_json(odds)
            await asyncio.sleep(2)  # Update every 2 seconds
    except WebSocketDisconnect:
        print("Client disconnected")
