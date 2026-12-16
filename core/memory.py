import psutil


def bytes_to_gb(b):
    return round(b / (1024 ** 3), 2)


def get_memory_info():
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()

    return {
        "ram_total_gb": bytes_to_gb(ram.total),
        "ram_used_gb": bytes_to_gb(ram.used),
        "ram_available_gb": bytes_to_gb(ram.available),
        "ram_percent": ram.percent,
        "swap_total_gb": bytes_to_gb(swap.total),
        "swap_used_gb": bytes_to_gb(swap.used),
        "swap_percent": swap.percent,
    }
