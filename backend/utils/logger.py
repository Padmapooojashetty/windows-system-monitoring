from datetime import datetime, timezone
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FILE = os.path.join(BASE_DIR, "service.log")

def write_log(level, message):
    time_utc = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    log_line = f"{time_utc} {level} {message}\n"

    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(log_line)
    except Exception as e:
        print("LOG ERROR:", e)

    print(log_line.strip())