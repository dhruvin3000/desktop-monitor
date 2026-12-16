import psutil
import time

_prev_io = psutil.disk_io_counters()
_prev_time = time.time()


def bytes_to_gb(b):
    return round(b / (1024 ** 3), 2)


def bytes_to_mb(b):
    return round(b / (1024 ** 2), 2)


def get_disk_info():
    global _prev_io, _prev_time

    partitions = []
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
            partitions.append({
                "device": part.device,
                "mountpoint": part.mountpoint,
                "fstype": part.fstype,
                "total_gb": bytes_to_gb(usage.total),
                "used_gb": bytes_to_gb(usage.used),
                "free_gb": bytes_to_gb(usage.free),
                "percent": usage.percent,
            })
        except PermissionError:
            continue

    # I/O speeds
    curr_io = psutil.disk_io_counters()
    curr_time = time.time()
    elapsed = curr_time - _prev_time

    read_speed = 0.0
    write_speed = 0.0

    if elapsed > 0 and _prev_io and curr_io:
        read_speed = bytes_to_mb((curr_io.read_bytes - _prev_io.read_bytes) / elapsed)
        write_speed = bytes_to_mb((curr_io.write_bytes - _prev_io.write_bytes) / elapsed)

    _prev_io = curr_io
    _prev_time = curr_time

    return {
        "partitions": partitions,
        "read_mb_s": max(0.0, read_speed),
        "write_mb_s": max(0.0, write_speed),
    }
