import warnings
import sys

_gputil_available = False
_pynvml_available = False
pynvml = None

try:
    import GPUtil
    _gputil_available = True
except ImportError:
    pass

try:
    # Suppress the FutureWarning from the pynvml shim package
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        import pynvml as pynvml
    pynvml.nvmlInit()
    _pynvml_available = True
except Exception:
    pynvml = None


def bytes_to_gb(b):
    return round(b / (1024 ** 3), 2)


def get_gpu_info():
    gpus = []

    if _pynvml_available and pynvml:
        try:
            count = pynvml.nvmlDeviceGetCount()
            for i in range(count):
                handle = pynvml.nvmlDeviceGetHandleByIndex(i)
                name = pynvml.nvmlDeviceGetName(handle)
                if isinstance(name, bytes):
                    name = name.decode()

                util = pynvml.nvmlDeviceGetUtilizationRates(handle)
                mem = pynvml.nvmlDeviceGetMemoryInfo(handle)
                try:
                    temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
                except Exception:
                    temp = None

                gpus.append({
                    "name": name,
                    "load_percent": util.gpu,
                    "mem_used_gb": bytes_to_gb(mem.used),
                    "mem_total_gb": bytes_to_gb(mem.total),
                    "mem_percent": round((mem.used / mem.total) * 100, 1) if mem.total > 0 else 0,
                    "temperature": temp,
                })
            return gpus
        except Exception:
            pass

    if _gputil_available:
        try:
            for g in GPUtil.getGPUs():
                gpus.append({
                    "name": g.name,
                    "load_percent": round(g.load * 100, 1),
                    "mem_used_gb": round(g.memoryUsed / 1024, 2),
                    "mem_total_gb": round(g.memoryTotal / 1024, 2),
                    "mem_percent": round((g.memoryUsed / g.memoryTotal) * 100, 1) if g.memoryTotal > 0 else 0,
                    "temperature": g.temperature,
                })
            return gpus
        except Exception:
            pass

    return []
