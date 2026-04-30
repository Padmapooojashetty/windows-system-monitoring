import psutil

def get_system_stats():
    try:
        battery = psutil.sensors_battery()

        return {
            "cpu": psutil.cpu_percent(interval=None),  # 🔥 non-blocking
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