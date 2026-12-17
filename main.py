import time
from logger_config import save_system_log
from minitor import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_running_processes,
    check_system_alerts,
    get_network_usage
)


def main():

    try:
        while True:


            print("\n===== SYSTEM HEALTH MONITOR =====")

            # CPU Monitoring
            cpu = get_cpu_usage()
            print("\nCPU Usage:", cpu, "%")

            # RAM Monitoring
            memory = get_memory_usage()
            print("\nRAM Usage:", memory["percentage"], "%")

            # Disk Monitoring
            disk = get_disk_usage()
            print("Disk Usage:", disk["percentage"], "%")

            # Network Monitoring
            network = get_network_usage()
            print("\nNETWORK INFORMATION")
            print("Data Sent:", network["sent"], "MB")
            print("Data Received:", network["received"], "MB")

            # Process Monitoring
            processes = get_running_processes()
            print("\nRUNNING PROCESSES:")

            for process in processes[:5]:
                print(
                    "PID:", process["pid"],
                    "| Name:", process["name"]
                )
            # Save monitoring data into log file
            save_system_log(cpu, memory, disk, network)

            # Health Alerts
            check_system_alerts()

            print("\nNext monitoring in 5 seconds...")
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        print("Thank you for using System Health Monitor!")


if __name__ == "__main__":
    main()