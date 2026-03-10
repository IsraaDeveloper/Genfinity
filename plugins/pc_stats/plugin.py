import psutil
import platform

def get_pc_stats(*args):
    """
    Returns current system resource usage.
    """
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    
    stats_text = (
        f"🖥️ **System Stats ({platform.system()})**\n\n"
        f"📊 CPU Usage: {cpu_usage}%\n"
        f"🧠 RAM: {memory.percent}% ({memory.used // (1024**2)}MB / {memory.total // (1024**2)}MB)\n"
        f"💾 Disk Usage: {disk.percent}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)"
    )
    return stats_text
