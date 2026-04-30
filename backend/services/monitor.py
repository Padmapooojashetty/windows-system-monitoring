import time
import threading
from datetime import datetime

from services.service_checker import (
    check_service,
    get_pm2_status,
    get_all_processes
)
from services.cache import CACHE
from services.system import get_system_stats
from config.loader import load_config
from services.email_alert import send_email   # ✅ FIXED IMPORT


# 🔥 LOG FUNCTION
LOG_FILE = r"C:\Users\padma\Downloads\windows\backend\service.log"

def write_log(level, message):
    time_utc = datetime.utcnow().isoformat() + "Z"
    line = f"{time_utc} {level} {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(line)


pm2_data = []
processes = []


# 🔥 refresh heavy data separately (non-blocking)
def refresh_heavy_data():
    global pm2_data, processes

    while True:
        try:
            pm2_data = get_pm2_status()
            processes = get_all_processes()
        except:
            pass

        time.sleep(2)


# 🔥 main monitor loop (CHANGE-BASED REAL-TIME)
def monitor_loop():
    print("✅ Monitor started...")

    prev_services = None
    prev_stats = None

    while True:
        start = time.time()

        try:
            config = load_config()
            services = config.get("services", [])

            results = []

            for s in services:
                results.append(check_service(s, pm2_data, processes))

            stats = get_system_stats()

            # 🔥 update ONLY when change happens
            if results != prev_services:
                CACHE["services"] = results

                # 🔥 LOG + EMAIL
                for s in results:
                    level = "INFO" if s["status"] == "Running" else "ERROR"
                    write_log(level, f"{s['name']} {s['status']}")

                    # 🔥 EMAIL ALERT (ONLY WHEN STOPPED)
                    if s["status"] == "Stopped":
                        try:
                            send_email(
                                subject=f"{s['name']} is DOWN",
                                body=f"Service {s['name']} has stopped.",
                                sender=config["email"]["sender"],
                                password=config["email"]["password"],
                                receiver=config["email"]["receiver"]
                            )
                        except Exception as e:
                            print("Email Error:", e)

                prev_services = results

            if stats != prev_stats:
                CACHE["stats"] = stats
                prev_stats = stats

        except Exception as e:
            print("Monitor Error:", e)

        elapsed = time.time() - start
        time.sleep(max(0, 0.5 - elapsed))


def start_monitoring():
    threading.Thread(target=refresh_heavy_data, daemon=True).start()
    threading.Thread(target=monitor_loop, daemon=True).start()