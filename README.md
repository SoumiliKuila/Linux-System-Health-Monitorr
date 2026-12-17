🖥️ Linux System Health Monitor

A Python-based system monitoring application designed to track system performance, monitor resource utilization, detect high resource usage, and display system health information through an interactive Streamlit dashboard.

🚀 Project Overview

The Linux System Health Monitor helps users monitor important system resources such as CPU, RAM, disk, network activity, and running processes.

It provides automatic monitoring, health alerts, logging, and automated testing to help understand system performance.

✨ Features

- CPU Monitoring: Tracks CPU utilization percentage.
- Memory Monitoring: Monitors RAM usage and availability.
- Disk Monitoring: Tracks disk space utilization.
- Network Monitoring: Measures data sent and received.
- Process Monitoring: Displays currently running processes.
- System Health Alerts: Detects high resource utilization.
- Automatic Monitoring: Collects system information at regular intervals.
- Logging System: Stores monitoring information in log files.
- Automated Testing: Uses Pytest to validate monitoring functions.
- Interactive Dashboard: Displays system performance metrics using Streamlit.

🛠️ Technologies Used

- Python
- Psutil
- Streamlit
- Pytest
- Linux
- Git and GitHub

📁 Project Structure

Linux-System-Health-Monitor/
│
├── tests/
│   └── test_monitor.py
│
├── logs/
│   └── system_health.log
│
├── main.py
├── monitor.py
├── logger_config.py
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/Linux-System-Health-Monitor.git

2. Navigate to the project folder

cd Linux-System-Health-Monitor

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

5. Install dependencies

pip install -r requirements.txt

▶️ How to Run

Run the system monitoring application

python main.py

Run the Streamlit dashboard

streamlit run dashboard.py

Run automated tests

python -m pytest tests/ -v

📊 Dashboard

The Streamlit dashboard provides a graphical representation of system performance, including CPU, RAM, and disk utilization.

🧪 Testing

The project includes automated tests using Pytest to validate:

- CPU usage monitoring
- Memory usage monitoring
- Disk usage monitoring
- Network usage monitoring

🎯 Project Objectives

- Understand system resource utilization.
- Learn Python-based system monitoring.
- Implement automated health checks.
- Practice error handling and logging.
- Develop an interactive monitoring dashboard.
- Gain practical experience with Linux system administration concepts.

🔮 Future Enhancements

- Historical performance charts.
- SQLite database integration.
- Advanced system health notifications.
- Detailed performance reports.
- Improved Linux-specific monitoring.

👩‍💻 Author

Soumili Kuila

GitHub: "SoumiliKuila" (https://github.com/SoumiliKuila)

---

⭐ If you find this project useful, consider giving it a star!
