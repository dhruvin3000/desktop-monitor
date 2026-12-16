import psutil


def get_top_processes(n=7):
    procs = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
        try:
            info = proc.info
            procs.append({
                "pid": info['pid'],
                "name": info['name'] or "unknown",
                "cpu_percent": round(info['cpu_percent'] or 0.0, 1),
                "mem_percent": round(info['memory_percent'] or 0.0, 1),
                "status": info['status'],
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    top_cpu = sorted(procs, key=lambda x: x['cpu_percent'], reverse=True)[:n]
    top_mem = sorted(procs, key=lambda x: x['mem_percent'], reverse=True)[:n]

    return {
        "by_cpu": top_cpu,
        "by_mem": top_mem,
    }
