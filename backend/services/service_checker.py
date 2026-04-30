import psutil
import socket
import subprocess
import json


# 🔥 get PM2 once (FAST) — JSON PARSE
def get_pm2_status():
    try:
        output = subprocess.check_output("pm2 jlist", shell=True).decode()
        return json.loads(output)
    except:
        return []


# 🔥 get all processes (⚡ FAST — NO BLOCKING)
def get_all_processes():
    processes = []

    # initialize CPU measurement
    psutil.cpu_percent(interval=None)

    for proc in psutil.process_iter(['pid', 'name']):
        try:
            cpu = proc.cpu_percent(interval=None)
            mem = proc.memory_percent()

            try:
                cmd = " ".join(proc.cmdline()).lower()
            except:
                cmd = ""

            processes.append({
                "pid": proc.info['pid'],
                "name": proc.info['name'],
                "cmd": cmd,
                "cpu_percent": cpu,
                "memory_percent": mem
            })

        except:
            pass

    return processes


# 🔥 main check (FINAL FIXED VERSION)
def check_service(service, pm2_data, processes):
    name = service.get("name", "").lower()
    process_name = service.get("process", "").lower()
    service_type = service.get("type", "").lower()

    total_cpu = 0
    total_mem = 0
    found = False

    # 🔥 STRONG MATCH (FIXED — handles all cases)
    for proc in processes:
        try:
            pname = proc.get("name", "").lower()
            pcmd = proc.get("cmd", "").lower()

            if (
                process_name in pname
                or process_name.replace(".exe", "") in pname
                or name in pname
                or name in pcmd
            ):
                found = True
                total_cpu += proc.get("cpu_percent", 0)
                total_mem += proc.get("memory_percent", 0)

        except:
            pass

    # 🔹 PM2 status
    if service_type == "pm2":
        status = "Stopped"

        for proc in pm2_data:
            try:
                if proc.get("name", "").lower() == name:
                    pm2_status = proc.get("pm2_env", {}).get("status", "").lower()

                    if pm2_status == "online":
                        status = "Running"
                    else:
                        status = "Stopped"

                    break
            except:
                pass

    # 🔹 NSSM (Windows services)
    elif service_type == "nssm":
        try:
            output = subprocess.check_output(
                f'sc query "{service["name"]}"',
                shell=True
            ).decode().lower()

            status = "Running" if "running" in output else "Stopped"

        except:
            status = "Stopped"

    # 🔹 SYSTEM (apps like notepad, chrome)
    elif service_type == "system":
        status = "Running" if found else "Stopped"

    else:
        status = "Running" if found else "Stopped"

    return {
        "name": service["name"],
        "status": status,
        "cpu": round(total_cpu, 2),
        "memory": round(total_mem, 2),
        "type": service_type
    }