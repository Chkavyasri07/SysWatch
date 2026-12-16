import psutil
import time
from pathlib import Path


def get_system_info():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage(str(Path.home().anchor))
    try:
        battery = psutil.sensors_battery()
    except (OSError, AttributeError):
        battery = None
    return {
        'cpu': psutil.cpu_percent(interval=None),
        'ram': memory.percent,
        'disk': disk.percent,
        'battery': battery.percent if battery else None,
        'uptime': int(time.time() - psutil.boot_time())
    }


def get_processes():
    processes = []
    for process in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            info = process.info
            if info['memory_info']:
                processes.append((info['pid'], info['name'], info['memory_info'].rss / 1024**2))
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    processes.sort(key=lambda item: item[2], reverse=True)
    return processes[:5]
