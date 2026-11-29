# This function detects processes with suspicious activity.
def detect_suspicious_activity(processes):

    suspicious_processes = []

    for process in processes:

        if process["pid"] == 0:
            continue

        reasons = []
        path = (process["path"] or "").lower()

        cpu = process["cpu"]
        memory = process["memory"]

        # Check CPU usage.
        if cpu > 95:
            reasons.append("Extremely High CPU Usage")
        elif cpu > 80:
            reasons.append("High CPU Usage")

        # Check RAM usage.
        if memory > 40:
            reasons.append("Extremely High RAM Usage")
        elif memory > 20:
            reasons.append("High RAM Usage")

        # Check executable location.
        if "\\temp\\" in path:
            reasons.append("Unusual Temp Location")

        elif "\\downloads\\" in path:
            reasons.append("Executable in Downloads")

        elif "\\public\\" in path:
            reasons.append("Executable in Public Folder")

        if reasons:

            score = calculate_risk_score(process)

            suspicious_processes.append({
                **process,
                "reasons": reasons,
                "risk_score": score,
                "severity": classify_risk(score)
            })

    return suspicious_processes


# This function calculates risk based on suspicious indicators.
def calculate_risk_score(process):

    score = 0

    cpu = process["cpu"]
    memory = process["memory"]
    path = (process["path"] or "").lower()

    if cpu > 95:
        score += 30
    elif cpu > 80:
        score += 20

    if memory > 40:
        score += 25
    elif memory > 20:
        score += 15

    if "\\temp\\" in path:
        score += 35

    elif "\\downloads\\" in path:
        score += 15

    elif "\\public\\" in path:
        score += 25

    return min(score, 100)


# This function classifies processes according to their risk score.
def classify_risk(score):

    if score >= 70:
        return "Critical"

    elif score >= 45:
        return "High"

    elif score >= 20:
        return "Moderate"

    else:
        return "Low"