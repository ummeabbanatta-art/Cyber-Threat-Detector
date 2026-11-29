from flask import Flask, render_template, jsonify

from alerts import create_alert
from database import (
    initialize_database,
    save_alert,
    get_alert_history
)
from monitor import get_running_processes, get_system_usage
from detector import detect_suspicious_activity


app = Flask(__name__)

# Tracks alerts already saved during this session.
previous_alerts = set()


# This function displays the main dashboard page.
@app.route("/")
def home():

    return render_template("index.html")


# This function provides live system and threat information.
@app.route("/api/status")
def system_status():

    processes = get_running_processes()
    system = get_system_usage()
    suspicious = detect_suspicious_activity(processes)

    # Save newly detected threats in the database.
    for process in suspicious:

        alert_key = (process["pid"], tuple(process["reasons"]))

        if alert_key not in previous_alerts:

            alert = create_alert(process)
            save_alert(alert)

            previous_alerts.add(alert_key)

    return jsonify({
        "total_processes": len(processes),
        "cpu": system["cpu"],
        "ram": system["ram"],
        "threats": len(suspicious),
        "suspicious_processes": suspicious
    })


# This function provides detailed information about running processes.
@app.route("/api/processes")
def process_list():

    processes = get_running_processes()

    return jsonify({
        "processes": processes
    })


# This function provides previously saved alert history.
@app.route("/api/alerts")
def alert_history():

    alerts = get_alert_history()

    return jsonify({
        "alerts": alerts
    })


# Initialize the database.
initialize_database()


# This function starts the local Flask server.
if __name__ == "__main__":

    app.run(debug=True)