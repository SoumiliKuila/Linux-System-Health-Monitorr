import logging
import os

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger("SystemMonitor")


def save_system_log(cpu, memory, disk, network):

    logger.info(
        f"CPU Usage: {cpu}% | "
        f"RAM Usage: {memory['percentage']}% | "
        f"Disk Usage: {disk['percentage']}% | "
        f"Network Sent: {network['sent']} MB | "
        f"Network Received: {network['received']} MB"
    )