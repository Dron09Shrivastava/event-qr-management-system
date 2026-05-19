console.log("Admin Dashboard Loaded");

// =========================
// LOAD DASHBOARD STATS
// =========================

async function loadStats() {

    try {

        const response = await fetch("/api/admin/stats");

        const data = await response.json();

        console.log("API DATA:", data);

        if (!data.success) {

            console.log("API failed");

            return;
        }

        // UPDATE COUNTS

        document.getElementById("participants-count").innerText =
            data.participants;

        document.getElementById("volunteers-count").innerText =
            data.volunteers;

        document.getElementById("logs-count").innerText =
            data.logs;

    }

    catch(error) {

        console.log("Dashboard Error:", error);
    }
}

// =========================
// START
// =========================

window.addEventListener("DOMContentLoaded", function () {

    loadStats();
});