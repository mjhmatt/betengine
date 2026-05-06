# ============================================================
# LESSON: Background Tasks
# ============================================================
# Run: uvicorn learn:app --reload
# ============================================================

from fastapi import FastAPI, BackgroundTasks
import time

app = FastAPI(title="BetEngine Background Tasks")

def send_notification(email: str, message: str):
    """Simulate sending an email (takes 3 seconds)."""
    print(f"Sending email to {email}...")
    time.sleep(3)  # Simulates slow email sending
    print(f"Email sent to {email}: {message}")

def log_bet_placement(bet_id: int, user_id: int, stake: float):
    """Log bet to analytics system (slow operation)."""
    print(f"Logging bet #{bet_id} to analytics...")
    time.sleep(2)
    print(f"Logged: user={user_id}, stake=${stake}")


@app.post("/api/v1/bets")
def place_bet(background_tasks: BackgroundTasks):
    """Place a bet — response returns immediately, notifications sent in background."""

    # Create the bet (fast)
    bet = {"id": 1, "user_id": 42, "stake": 50, "status": "pending"}

    # Queue background work (doesn't block the response)
    background_tasks.add_task(send_notification, "user@example.com", "Bet placed!")
    background_tasks.add_task(log_bet_placement, bet["id"], bet["user_id"], bet["stake"])

    # Response returns IMMEDIATELY — background tasks run after
    return {"message": "Bet placed!", "bet": bet}


@app.post("/api/v1/admin/settle/{match_id}")
def settle_match(match_id: int, background_tasks: BackgroundTasks):
    """Settle a match — notify all affected users in background."""
    # Simulate settling 5 bets
    for i in range(5):
        background_tasks.add_task(
            send_notification,
            f"user{i}@example.com",
            f"Your bet on match {match_id} has been settled!"
        )
    return {"message": f"Match {match_id} settled, 5 notifications queued"}


# NOTE: For heavy tasks (ML, large file processing, scheduled jobs),
# use Celery + Redis instead of BackgroundTasks.
# BackgroundTasks is great for quick fire-and-forget work like emails and logging.
