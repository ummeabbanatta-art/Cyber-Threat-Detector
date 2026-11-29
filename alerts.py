from datetime import datetime

# This function creates an alert for a suspicious process.
def create_alert(process):

    return {
        "process_name": process["name"],
        "pid": process["pid"],
        "reason": ", ".join(process["reasons"]),
        "risk_score": process["risk_score"],
        "severity": process["severity"],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }