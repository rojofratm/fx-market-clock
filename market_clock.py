"""Indicative weekday FX session hours in local time."""
from datetime import datetime
from zoneinfo import ZoneInfo
SESSIONS = {"Sydney": "Australia/Sydney", "Tokyo": "Asia/Tokyo", "London": "Europe/London", "New York": "America/New_York"}
def status(moment):
    if moment.tzinfo is None:
        raise ValueError("Timezone-aware datetime required")
    result = {}
    for city, zone in SESSIONS.items():
        local = moment.astimezone(ZoneInfo(zone))
        start = 9 if city in ("Tokyo", "New York") else 8
        result[city] = {"local_time": local.isoformat(), "active": local.weekday() < 5 and start <= local.hour < start + 9}
    return result
if __name__ == "__main__":
    import json
    from datetime import timezone
    print(json.dumps(status(datetime.now(timezone.utc)),indent=2))
