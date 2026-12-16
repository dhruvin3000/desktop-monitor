import psutil


def get_battery_info():
    battery = psutil.sensors_battery()
    if battery is None:
        return {"available": False}

    secs_left = battery.secsleft
    time_str = "N/A"
    if secs_left != psutil.POWER_TIME_UNLIMITED and secs_left != psutil.POWER_TIME_UNKNOWN and secs_left > 0:
        hours = secs_left // 3600
        minutes = (secs_left % 3600) // 60
        time_str = f"{int(hours)}h {int(minutes)}m"

    return {
        "available": True,
        "percent": round(battery.percent, 1),
        "plugged_in": battery.power_plugged,
        "time_remaining": time_str,
        "charging": battery.power_plugged and battery.percent < 100,
    }
