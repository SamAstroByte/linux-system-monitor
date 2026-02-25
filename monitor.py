import psutil
import time
import os

def clear():
    os.system('clear')

while True:
    clear()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    processes = len(psutil.pids())

    print("=== Linux System Monitor ===\n")

    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Total Processes: {processes}")

    time.sleep(1)
