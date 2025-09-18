from datetime import datetime, timezone

def utcnow_iso():
    return datetime.now(timezone.utc).replace(tzinfo=None).isoformat()
