import time

from monitor import (
    get_running_processes,
    get_system_usage,
    initialize_process_cpu
)

from detector import detect_suspicious_activity
from alerts import create_alert
from database import initialize_database, save_alert


# This function runs the complete cyber threat monitoring system.
def main():

    initialize_database()
    initialize_process_cpu()

    previous_alerts = set()

    while True:

        processes = get_running_processes()
        system = get_system_usage()

        suspicious = detect_suspicious_activity(processes)

        print("\n===== CYBER THREAT DETECTOR =====")
        print(f"Total Processes: {len(processes)}")
        print(f"CPU Usage: {system['cpu']}%")
        print(f"RAM Usage: {system['ram']}%")

        print("\n--- SUSPICIOUS PROCESSES ---")

        for process in suspicious:

            alert_key = (process["pid"], tuple(process["reasons"]))

            if alert_key not in previous_alerts:

                alert = create_alert(process)
                save_alert(alert)

                previous_alerts.add(alert_key)

                print(
                    f"\n{alert['process_name']} | "
                    f"PID: {alert['pid']} | "
                    f"Risk: {alert['risk_score']} | "
                    f"Severity: {alert['severity']}"
                )

                print(f"Reason: {alert['reason']}")
                print(f"Time: {alert['timestamp']}")

        print("\nRefreshing in 3 seconds...")
        time.sleep(3)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCyber Threat Detector stopped safely.")