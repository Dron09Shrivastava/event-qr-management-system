async function loadVolunteerStats() {

    try {

        const response =
            await fetch("/api/admin/stats");

        const data =
            await response.json();

        if(!data.success){

            return;
        }

        document.getElementById(
            "volunteer-total-users"
        ).innerText =
            data.participants;

        document.getElementById(
            "volunteer-inside"
        ).innerText =
            data.logs;

        document.getElementById(
            "volunteer-outside"
        ).innerText =
            data.volunteers;

    } catch(error){

        console.log(error);
    }
}

loadVolunteerStats();