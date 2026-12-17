import psutil
import os


def get_cpu_usage():
    """Get CPU usage percentage."""
    cpu = psutil.cpu_percent(interval=1)
    return cpu


def get_memory_usage():
    """Get RAM usage information."""
    memory = psutil.virtual_memory()

    return {
        "total": round(memory.total / (1024 ** 3), 2),
        "used": round(memory.used / (1024 ** 3), 2),
        "percentage": memory.percent
    }


def get_disk_usage():
    """Get disk usage information."""
    disk_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(disk_path)

    return {
        "total": round(disk.total / (1024 ** 3), 2),
        "used": round(disk.used / (1024 ** 3), 2),
        "percentage": disk.percent
    }
def get_running_processes():
    """Get currently running processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "cpu_percent", "memory_percent"]
    ):
        try:
            processes.append(process.info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes
def check_system_alerts():
    """Check system resource usage and display alerts."""

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent

    print("\n===== SYSTEM HEALTH ALERTS =====")

    if cpu > 80:
        print("WARNING: High CPU usage!")
    else:
        print("CPU Status: Normal")

    if memory > 80:
        print("WARNING: High RAM usage!")
    else:
        print("RAM Status: Normal")

    if disk > 80:
        print("WARNING: High Disk usage!")
    else:
        print("Disk Status: Normal")
        
def get_network_usage():
    """Get network data transfer information."""

    network = psutil.net_io_counters()

    sent = round(network.bytes_sent / (1024 ** 2), 2)
    received = round(network.bytes_recv / (1024 ** 2), 2)

    return {
        "sent": sent,
        "received": received
    }