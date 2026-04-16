print("[INFO] NEW APP RUNNING 🚀")

from flask import Flask, jsonify
from flask_cors import CORS
import psutil
import socket
from datetime import datetime
import yaml
import threading
import time

app = Flask(__name__)
CORS(app)

LOG_FILE = r"C:\Users\padma\Downloads\windows\backend\service.log"

# -------------------------------
# LOAD CONFIG (SAFE)
# -------------------------------
def load_config():
    try:
        with open("../monitor-app/config.yaml", "r") as file:
            return yaml.safe_load(file) or {}
    except Exception as e:
        print("[ERROR] Config load failed:", e)
        return {}

# -------------------------------
# CHECK PORT
# -------------------------------
def check_port(port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            result = sock.connect_ex(("127.0.0.1", port))
            return "Running" if result == 0 else "Stopped"
    except:
        return "Stopped"

# -------------------------------
# CHECK MONGODB
# -------------------------------
def check_mongodb():
    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'] and 'mongod' in proc.info['name'].lower():
                return "Running"
        except:
            pass
    return "Stopped"

# -------------------------------
# SYSTEM STATS (FOR UI 🔥)
# -------------------------------
def get_system_stats():
    try:
        battery = psutil.sensors_battery()
        return {
            "cpu": psutil.cpu_percent(interval=1),
            "ram": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage('C:\\').percent,
            "battery": {
                "percent": battery.percent if battery else 0,
                "plugged": battery.power_plugged if battery else False
            }
        }
    except:
        return {
            "cpu": 0,
            "ram": 0,
            "disk": 0,
            "battery": {"percent": 0, "plugged": False}
        }

# -------------------------------
# LOG FUNCTION
# -------------------------------
def write_log(level, message):
    time_utc = datetime.utcnow().isoformat() + "Z"
    log_line = f"{time_utc} {level} {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(log_line)

    print(log_line.strip())

# -------------------------------
# MONITOR SERVICES (CONTINUOUS)
# -------------------------------
def monitor_services():
    config = load_config()
    services = config.get("services", [])

    for service in services:
        name = service.get("name")
        port = service.get("port")

        if name and "mongo" in name.lower():
            status = check_mongodb()
        elif port:
            status = check_port(port)
        else:
            status = "Stopped"

        # 🔥 ALWAYS LOG
        if status == "Running":
            write_log("INFO", f"{name} is RUNNING")
        else:
            write_log("ERROR", f"{name} is STOPPED")

# -------------------------------
# AUTO MONITOR (INTERVAL FROM YAML)
# -------------------------------
def start_monitoring():
    def loop():
        while True:
            config = load_config()
            interval = int(config.get("interval") or 30)

            monitor_services()
            time.sleep(interval)

    threading.Thread(target=loop, daemon=True).start()

# -------------------------------
# SERVICES API (FOR UI)
# -------------------------------
@app.route("/services")
def services():
    config = load_config()
    result = []

    for service in config.get("services", []):
        name = service.get("name")
        port = service.get("port")

        if name and "mongo" in name.lower():
            status = check_mongodb()
        elif port:
            status = check_port(port)
        else:
            status = "Stopped"

        result.append({
            "name": name,
            "status": status
        })

    return jsonify(result)

# -------------------------------
# STATS API (FOR UI 🔥)
# -------------------------------
@app.route("/stats")
def stats():
    return jsonify(get_system_stats())

# -------------------------------
# START SERVER
# -------------------------------
if __name__ == "__main__":
    start_monitoring()
    from waitress import serve
    serve(app, host="0.0.0.0", port=5000)