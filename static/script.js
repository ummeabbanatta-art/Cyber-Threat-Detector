// Stores CPU and RAM usage history.
const chartLabels = [];
const cpuHistory = [];
const ramHistory = [];

// Initializes the CPU and RAM charts.
const cpuChart = new Chart(
    document.getElementById("cpu-chart"),
    {
        type: "line",
        data: {
            labels: chartLabels,
            datasets: [{
                label: "CPU Usage (%)",
                data: cpuHistory,
                borderColor: "#36C5F0",
                backgroundColor: "rgba(54, 197, 240, 0.15)",
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: 0,
                    max: 100
                }
            }
        }
    }
);

const ramChart = new Chart(
    document.getElementById("ram-chart"),
    {
        type: "line",
        data: {
            labels: chartLabels,
            datasets: [{
                label: "RAM Usage (%)",
                data: ramHistory,
                borderColor: "#A78BFA",
                backgroundColor: "rgba(167, 139, 250, 0.15)",
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: 0,
                    max: 100
                }
            }
        }
    }
);

// Stores recently detected threats for 60 seconds.
const recentThreats = new Map();
// Controls process list display.
let showAllProcesses = false;
let processSearchTerm = "";


// This function fetches live system data from the Flask backend.
async function updateDashboard() {

    try {
        const response = await fetch("/api/status");

        if (!response.ok) {
            throw new Error("Unable to fetch system data");
        }

        const data = await response.json();

        // Add current CPU and RAM readings to chart history.
const currentTime = new Date().toLocaleTimeString();

chartLabels.push(currentTime);
cpuHistory.push(data.cpu);
ramHistory.push(data.ram);

// Keep only the latest 20 readings.
if (chartLabels.length > 20) {
    chartLabels.shift();
    cpuHistory.shift();
    ramHistory.shift();
}

// Refresh both charts.
cpuChart.update();
ramChart.update();

        // Update dashboard metrics.
        document.getElementById("process-count").textContent =
            data.total_processes;

        document.getElementById("cpu-usage").textContent =
            data.cpu + "%";

        document.getElementById("ram-usage").textContent =
            data.ram + "%";

        document.getElementById("threat-count").textContent =
            data.threats;

        // Store newly detected threats.
        const now = Date.now();

        data.suspicious_processes.forEach(process => {

            const key = process.pid;

            recentThreats.set(key, {
                ...process,
                lastDetected: now
            });

        });

        // Remove threats older than 60 seconds.
        for (const [key, process] of recentThreats) {

            if (now - process.lastDetected > 60000) {
                recentThreats.delete(key);
            }
        }

        // Display recently detected threats.
        const threatTable = document.getElementById("threat-table");
        threatTable.innerHTML = "";

        if (recentThreats.size === 0) {

            threatTable.innerHTML =
                '<tr><td colspan="5" class="empty">No suspicious processes detected.</td></tr>';

        } else {

            recentThreats.forEach(process => {

                const row = document.createElement("tr");

                const values = [
                    process.name,
                    process.pid,
                    process.risk_score,
                    process.severity,
                    process.reasons.join(", ")
                ];

                values.forEach((value, index) => {

                    const cell = document.createElement("td");
                    cell.textContent = value;

                    if (index === 3) {
                        cell.className = "severity " + process.severity;
                    }

                    row.appendChild(cell);
                });

                threatTable.appendChild(row);
            });
        }

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}

// This function fetches and displays running processes.
async function updateProcesses() {

    try {
        const response = await fetch("/api/processes");

        if (!response.ok) {
            throw new Error("Unable to fetch processes");
        }

        const data = await response.json();

        const processTable = document.getElementById("process-table");
        const processSummary = document.getElementById("process-summary");

        // Sort processes by CPU usage (highest first).
        const sortedProcesses = data.processes.sort(
            (a, b) => (b.cpu || 0) - (a.cpu || 0)
        );

        // Filter processes using search input.
        const filteredProcesses = sortedProcesses.filter(process => {

            const name = process.name.toLowerCase();
            const pid = String(process.pid);

            return name.includes(processSearchTerm) ||
                   pid.includes(processSearchTerm);

        });

        // Display top 50 or all filtered processes.
        const displayedProcesses =
            showAllProcesses || processSearchTerm
                ? filteredProcesses
                : filteredProcesses.slice(0, 50);

        processTable.innerHTML = "";

        displayedProcesses.forEach(process => {

            const row = document.createElement("tr");

            const values = [
                process.name,
                process.pid,
                Number(process.cpu || 0).toFixed(1) + "%",
                Number(process.memory || 0).toFixed(1) + "%",
                process.path || "Access Denied"
            ];

            values.forEach(value => {

                const cell = document.createElement("td");
                cell.textContent = value;
                cell.title = value;

                row.appendChild(cell);
            });

            processTable.appendChild(row);
        });

        // Update process count message.
        processSummary.textContent =
            `Showing ${displayedProcesses.length} of ${filteredProcesses.length} processes`;

        if (displayedProcesses.length === 0) {
            processTable.innerHTML =
                '<tr><td colspan="5" class="empty">No processes found.</td></tr>';
        }

    } catch (error) {
        console.error("Process Monitor error:", error);
    }
}

// This function fetches and displays saved alert history.
async function updateAlertHistory() {

    try {
        const response = await fetch("/api/alerts");

        if (!response.ok) {
            throw new Error("Unable to fetch alert history");
        }

        const data = await response.json();

        const historyTable =
            document.getElementById("alert-history-table");

        historyTable.innerHTML = "";

        if (data.alerts.length === 0) {

            historyTable.innerHTML =
                '<tr><td colspan="6" class="empty">No alert history available.</td></tr>';

        } else {

            data.alerts.forEach(alert => {

                const row = document.createElement("tr");

                const values = [
                    alert.process_name,
                    alert.pid,
                    alert.risk_score,
                    alert.severity,
                    alert.reason,
                    alert.timestamp
                ];

                values.forEach((value, index) => {

                    const cell = document.createElement("td");
                    cell.textContent = value;

                    if (index === 3) {
                        cell.className = "severity " + alert.severity;
                    }

                    row.appendChild(cell);
                });

                historyTable.appendChild(row);
            });
        }

    } catch (error) {
        console.error("Alert History error:", error);
    }
}

// This function handles process search and Show All button.
function setupProcessControls() {

    const searchInput = document.getElementById("process-search");
    const toggleButton = document.getElementById("toggle-processes");

    // Search processes by name or PID.
    searchInput.addEventListener("input", function () {

        processSearchTerm = searchInput.value.trim().toLowerCase();

        updateProcesses();

    });

    // Toggle between Top 50 and all processes.
    toggleButton.addEventListener("click", function () {

        showAllProcesses = !showAllProcesses;

        toggleButton.textContent =
            showAllProcesses ? "Show Top 50" : "Show All";

        updateProcesses();

    });
}

// This function refreshes dashboard information every three seconds.
function startDashboard() {
    
    setupProcessControls();
    updateDashboard();
    updateProcesses();
    updateAlertHistory();

    setInterval(updateDashboard, 3000);
    setInterval(updateProcesses, 3000);
    setInterval(updateAlertHistory, 5000);
}

startDashboard();