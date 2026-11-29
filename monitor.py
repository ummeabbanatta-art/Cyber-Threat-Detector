import psutil

# This function gets information about all accessible running processes.
def get_running_processes():

    processes = []

    for process in psutil.process_iter():

        try:
            if process.pid == 0:
                continue

            with process.oneshot():

                pid = process.pid
                name = process.name()
                cpu = process.cpu_percent(interval=None)
                memory = process.memory_percent()
                path = process.exe()

            processes.append({
                "pid": pid,
                "name": name,
                "cpu": min(cpu or 0, 100),
                "memory": memory,
                "path": path
            })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    return processes

# This function monitors the overall CPU and RAM usage of the computer.
def get_system_usage():

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    return {
        "cpu": cpu_usage,
        "ram": memory.percent,
        "total_ram": round(memory.total / (1024 ** 3), 2),
        "available_ram": round(memory.available / (1024 ** 3), 2)
    }

# This function initializes CPU measurement for all running processes.
def initialize_process_cpu():

    for process in psutil.process_iter():

        try:
            process.cpu_percent(interval=None)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

