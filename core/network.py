import psutil
import time

_prev_net = psutil.net_io_counters()
_prev_time = time.time()


def bytes_to_kb(b):
    return round(b / 1024, 1)


def bytes_to_mb(b):
    return round(b / (1024 ** 2), 2)


def bytes_to_gb(b):
    return round(b / (1024 ** 3), 2)


def get_network_info():
    global _prev_net, _prev_time

    curr_net = psutil.net_io_counters()
    curr_time = time.time()
    elapsed = curr_time - _prev_time

    upload_kb = 0.0
    download_kb = 0.0

    if elapsed > 0 and _prev_net:
        upload_kb = bytes_to_kb((curr_net.bytes_sent - _prev_net.bytes_sent) / elapsed)
        download_kb = bytes_to_kb((curr_net.bytes_recv - _prev_net.bytes_recv) / elapsed)

    _prev_net = curr_net
    _prev_time = curr_time

    # Format as KB/s or MB/s
    def fmt_speed(kb):
        if kb >= 1024:
            return f"{round(kb/1024, 2)} MB/s"
        return f"{max(0.0, round(kb, 1))} KB/s"

    return {
        "upload_kb_s": max(0.0, upload_kb),
        "download_kb_s": max(0.0, download_kb),
        "upload_str": fmt_speed(max(0.0, upload_kb)),
        "download_str": fmt_speed(max(0.0, download_kb)),
        "total_sent_gb": bytes_to_gb(curr_net.bytes_sent),
        "total_recv_gb": bytes_to_gb(curr_net.bytes_recv),
        "packets_sent": curr_net.packets_sent,
        "packets_recv": curr_net.packets_recv,
    }
