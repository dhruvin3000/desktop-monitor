import psutil

try:
    import wmi
    _wmi = wmi.WMI(namespace="root\\OpenHardwareMonitor")
    _wmi_available = True
except Exception:
    _wmi_available = False

try:
    import wmi as _wmi_mod
    _wmi_std = _wmi_mod.WMI()
    _wmi_std_available = True
except Exception:
    _wmi_std_available = False


def get_cpu_info():
    freq = psutil.cpu_freq()
    per_core = psutil.cpu_percent(percpu=True)
    total = psutil.cpu_percent()
    count_physical = psutil.cpu_count(logical=False) or 0
    count_logical = psutil.cpu_count(logical=True) or 0

    temp = None
    # Try OpenHardwareMonitor WMI first
    if _wmi_available:
        try:
            sensors = _wmi.Sensor()
            for s in sensors:
                if s.SensorType == "Temperature" and "CPU" in s.Name:
                    temp = float(s.Value)
                    break
        except Exception:
            pass

    # Fallback: psutil temps (works on some systems)
    if temp is None:
        try:
            temps = psutil.sensors_temperatures()
            if temps:
                for key in ("coretemp", "cpu_thermal", "k10temp", "acpitz"):
                    if key in temps and temps[key]:
                        temp = temps[key][0].current
                        break
        except Exception:
            pass

    name = "Unknown CPU"
    try:
        if _wmi_std_available:
            for cpu in _wmi_std.Win32_Processor():
                name = cpu.Name.strip()
                break
    except Exception:
        pass

    return {
        "name": name,
        "total_percent": total,
        "per_core": per_core,
        "physical_cores": count_physical,
        "logical_cores": count_logical,
        "freq_current": round(freq.current, 0) if freq else None,
        "freq_max": round(freq.max, 0) if freq else None,
        "temperature": round(temp, 1) if temp is not None else None,
    }
