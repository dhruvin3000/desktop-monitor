import psutil
import platform
import socket
import time
import datetime


def get_system_info():
    boot_time = psutil.boot_time()
    uptime_secs = time.time() - boot_time
    hours = int(uptime_secs // 3600)
    minutes = int((uptime_secs % 3600) // 60)
    uptime_str = f"{hours}h {minutes}m"

    return {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "os_version": platform.version(),
        "architecture": platform.machine(),
        "boot_time": datetime.datetime.fromtimestamp(boot_time).strftime("%Y-%m-%d %H:%M"),
        "uptime": uptime_str,
        "python_version": platform.python_version(),
    }
