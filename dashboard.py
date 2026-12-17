import streamlit as st
import psutil
import time

st.set_page_config(
    page_title="Linux System Health Monitor",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Linux System Health Monitor")
st.caption("Real-time system performance dashboard")

# Get system information
cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("/")

# Display metrics
col1, col2, col3 = st.columns(3)

col1.metric("CPU Usage", f"{cpu}%")
col2.metric("RAM Usage", f"{memory.percent}%")
col3.metric("Disk Usage", f"{disk.percent}%")

st.subheader("System Health Status")

if cpu > 80 or memory.percent > 80 or disk.percent > 80:
    st.warning("High resource usage detected!")
else:
    st.success("System Health: Normal")

st.subheader("Memory Information")

st.write(f"Total RAM: {memory.total / (1024**3):.2f} GB")
st.write(f"Used RAM: {memory.used / (1024**3):.2f} GB")

st.subheader("Disk Information")

st.write(f"Total Disk: {disk.total / (1024**3):.2f} GB")
st.write(f"Used Disk: {disk.used / (1024**3):.2f} GB")
cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage("C:\\")
# Display system metrics

st.subheader("System Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="CPU Usage",
        value=f"{cpu}%"
    )

with col2:
    st.metric(
        label="RAM Usage",
        value=f"{memory.percent}%"
    )

with col3:
    st.metric(
        label="Disk Usage",
        value=f"{disk.percent}%"
    )
# Performance Charts

st.subheader("Performance Monitoring")

# Create columns
col1, col2 = st.columns(2)

with col1:
    st.write("CPU Usage")
    st.line_chart({"CPU": [cpu]})

with col2:
    st.write("RAM Usage")
    st.line_chart({"RAM": [memory.percent]})

st.subheader("Disk Usage")
st.bar_chart({"Disk": [disk.percent]})