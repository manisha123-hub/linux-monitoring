import psutil
import platform
from datetime import datetime


def get_system_metrics():

    # CPU information
    cpu_cores = psutil.cpu_count()
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory information
    memory = psutil.virtual_memory()

    # Disk information
    disk = psutil.disk_usage("/")

    # Return all metrics
    return {
        "system": platform.system(),
        "hostname": platform.node(),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "cpu_cores": cpu_cores,
        "cpu_usage": cpu_usage,

        "total_ram": round(memory.total / (1024 ** 3), 2),
        "used_ram": round(memory.used / (1024 ** 3), 2),
        "memory_usage": memory.percent,

        "total_disk": round(disk.total / (1024 ** 3), 2),
        "used_disk": round(disk.used / (1024 ** 3), 2),
        "disk_usage": disk.percent
    }
