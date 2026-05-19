console.log("Volunteer Dashboard Loaded");

// =========================
// LOAD STATS
// =========================

async function loadVolunteerStats() {

    try {

        const response =
            await fetch("/api/volunteer/stats");

        const data =
            await response.json();

        console.log(data);

        if(!data.success){

            console.log("Failed to load");

            return;
        }

        document.getElementById(
            "volunteer-total-users"
        ).innerText =
            data.participants;

        document.getElementById(
            "volunteer-inside"
        ).innerText =
            data.checked_in;

        document.getElementById(
            "volunteer-outside"
        ).innerText =
            data.checked_out;

    }

    catch(error){

        console.log(error);
    }
}

// =========================
// START
// =========================

window.onload = function(){

    loadVolunteerStats();
};