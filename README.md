# Cyber Threat & Suspicious Process Detector

A Python-based system monitoring application that detects potentially suspicious process activities using rule-based detection and risk scoring.

## Overview

The Cyber Threat & Suspicious Process Detector monitors running processes, CPU utilization, RAM consumption, and executable file locations. It identifies processes matching predefined suspicious activity rules and displays the results through a real-time web dashboard.

## Features

- Real-time process monitoring
- Process identification using PID
- CPU and RAM usage monitoring
- Executable path inspection
- Rule-based suspicious activity detection
- Risk scoring and severity classification
- SQLite-based security alert history
- Process search and filtering
- Live CPU and RAM performance graphs
- Flask-based web dashboard

## Technologies Used

- Python
- Flask
- psutil
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## Project Structure

```text
Cyber-Threat-Detector/
│
├── database/
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
│
├── monitor.py
├── detector.py
├── alerts.py
├── database.py
├── web_app.py
├── main.py
├── test_process.py
├── test_detector.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Cyber-Threat-Detector
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask application:

```bash
python web_app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Detection Methodology

The system uses predefined rules to identify potentially suspicious processes.

| Indicator | Risk Score |
|---|---:|
| High CPU Usage | 20 |
| Extremely High CPU Usage | 30 |
| High RAM Usage | 15 |
| Extremely High RAM Usage | 25 |
| Temp Folder Execution | 35 |
| Downloads Folder Execution | 15 |
| Public Folder Execution | 25 |

Risk scores are combined and capped at 100.

### Severity Classification

| Risk Score | Severity |
|---|---|
| 0–19 | Low |
| 20–44 | Moderate |
| 45–69 | High |
| 70–100 | Critical |

## Testing

The project includes controlled CPU testing and synthetic detection tests to validate the monitoring and risk-scoring mechanisms.

## Limitations

- Uses rule-based detection rather than machine learning.
- High resource consumption does not necessarily indicate malware.
- Does not perform complete malware signature analysis.
- Does not automatically terminate suspicious processes.
- Designed primarily for local Windows system monitoring.

## Future Improvements

- Machine-learning-based threat classification
- Network activity monitoring
- File integrity monitoring
- Advanced behavioral analysis
- Exportable security reports

## Disclaimer

This project is an academic system-monitoring prototype. It is not a replacement for commercial antivirus or endpoint security software.

## Author
Umme Abban 

**BS Artificial Intelligence — 5th Semester**