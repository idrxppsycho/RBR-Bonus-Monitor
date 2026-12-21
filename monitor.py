import json
from datetime import datetime, timezone
from pathlib import Path

STATUS_FILE = Path("status.json")
CHECK_INTERVAL_MINUTES = 5
BONUS_INTERVAL_MINUTES = 30

now = datetime.now(timezone.utc)
if STATUS_FILE.exists():
    try:
        data = json.loads(STATUS_FILE.read_text())
    except (json.JSONDecodeError, OSError):
        data = {}
else:
    data = {}

events = data.get("events", [])
events.insert(0, {
    "time": now.isoformat(),
    "type": "warning",
    "message": (
        "Scheduled check ran. No developer-authorized Rocket Bot Royale "
        "bonus-claim connector is configured, so no game account was accessed "
        "and no bonus was claimed."
    )
})
events = events[:100]

last_success = data.get("last_success")
next_bonus = None
if last_success:
    from datetime import timedelta
    last_dt = datetime.fromisoformat(last_success)
    next_bonus = (last_dt + timedelta(minutes=BONUS_INTERVAL_MINUTES)).isoformat()

data.update({
    "status": "Not connected — claiming integration unavailable",
    "worker": "Scheduled GitHub Actions workflow",
    "check_interval_minutes": CHECK_INTERVAL_MINUTES,
    "bonus_interval_minutes": BONUS_INTERVAL_MINUTES,
    "last_check": now.isoformat(),
    "last_success": last_success,
    "next_expected_bonus": next_bonus,
    "total_successful_claims": data.get("total_successful_claims", 0),
    "events": events,
    "note": (
        "This workflow proves the scheduled cloud check is running. "
        "It does not sign in to Rocket Bot Royale or collect bonuses. "
        "Only add a connector explicitly authorized by the game developer."
    )
})
STATUS_FILE.write_text(json.dumps(data, indent=2) + "\n")
