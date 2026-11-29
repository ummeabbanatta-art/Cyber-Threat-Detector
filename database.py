import sqlite3
import os


# This function creates the database and alerts table.
def initialize_database():

    os.makedirs("database", exist_ok=True)
    connection = sqlite3.connect("database/alerts.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT,
            pid INTEGER,
            reason TEXT,
            risk_score INTEGER,
            severity TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()
    connection.close()


# This function saves an alert in the database.
def save_alert(alert):

    connection = sqlite3.connect("database/alerts.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO alerts
        (process_name, pid, reason, risk_score, severity, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        alert["process_name"],
        alert["pid"],
        alert["reason"],
        alert["risk_score"],
        alert["severity"],
        alert["timestamp"]
    ))

    connection.commit()
    connection.close()

# This function retrieves saved alerts from the database.
def get_alert_history():

    connection = sqlite3.connect("database/alerts.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY id DESC
    """)

    alerts = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return alerts