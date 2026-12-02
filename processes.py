import psutil
import time
from datetime import datetime


def monitor_processes():

    while True:

        processes = []

        for process in psutil.process_iter(
            ['pid', 'name', 'memory_percent']
        ):
            try:
                process.cpu_percent()
                processes.append(process)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        time.sleep(2)

        for process in processes:
            try:
                processes_data = process.info
                processes_data['cpu_percent'] = process.cpu_percent()
                processes_data['memory_percent'] = process.memory_percent()

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        print("\033[2J\033[H", end="")

        print("===== LIVE LINUX PROCESS MONITOR =====")
        print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Refreshing every 2 seconds\n")

        print(f"{'PID':<10}{'PROCESS':<25}{'CPU %':<12}{'RAM %':<10}")
        print("-" * 60)

        process_list = []

        for process in processes:
            try:
                process_list.append({
                    "pid": process.pid,
                    "name": process.name(),
                    "cpu": process.cpu_percent(),
                    "memory": process.memory_percent()
                })

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        process_list.sort(
            key=lambda p: p["cpu"],
            reverse=True
        )

        for process in process_list[:10]:
            print(
                f"{process['pid']:<10}"
                f"{process['name'][:24]:<25}"
                f"{process['cpu']:<12.2f}"
                f"{process['memory']:<10.2f}"
            )


if __name__ == "__main__":
    monitor_processes()
