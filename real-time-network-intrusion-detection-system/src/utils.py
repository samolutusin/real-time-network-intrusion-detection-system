import json
from datetime import datetime, timezone
from pathlib import Path

def utc_timestamp():
    return datetime.now(timezone.utc).isoformat()

def log_alert(path: Path, record: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
