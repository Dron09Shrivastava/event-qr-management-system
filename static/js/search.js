console.log("Search Page Loaded");

const searchBtn =
    document.getElementById("searchBtn");

const attendanceResult =
    document.getElementById("attendanceResult");


searchBtn.addEventListener("click", async function(){

    const participantId =
        document.getElementById("searchInput")
        .value
        .trim();

    if(!participantId){

        alert("Enter Participant ID");

        return;
    }

    attendanceResult.innerHTML =
        "Searching...";

    try {

        const response = await fetch(
            `/api/search/${participantId}`
        );

        const result = await response.json();

        if(!result.success){

            attendanceResult.innerHTML = `
                <p>${result.message}</p>
            `;

            return;
        }

        const participant =
            result.participant;

        const attendance =
            result.attendance;

        let logsHTML = "";

        if(attendance.length === 0){

            logsHTML =
                "<p>No attendance records</p>";

        } else {

            attendance.forEach(log => {

                logsHTML += `

                    <div class="log-box">

                        <p>
                            <strong>Status:</strong>
                            ${log.status}
                        </p>

                        <p>
                            <strong>Check In:</strong>
                            ${log.check_in || "-"}
                        </p>

                        <p>
                            <strong>Check Out:</strong>
                            ${log.check_out || "-" }
                        </p>

                    </div>
                `;
            });
        }

        attendanceResult.innerHTML = `

            <h2>User Details</h2>

            <p>
                <strong>Name:</strong>
                ${participant.name}
            </p>

            <p>
                <strong>ID:</strong>
                ${participant.participant_id}
            </p>

            <p>
                <strong>Email:</strong>
                ${participant.email}
            </p>

            <p>
                <strong>Phone:</strong>
                ${participant.phone}
            </p>

            <p>
                <strong>College:</strong>
                ${participant.college}
            </p>

            <p>
                <strong>Branch:</strong>
                ${participant.branch}
            </p>

            <p>
                <strong>Year:</strong>
                ${participant.year}
            </p>

            <hr>

            <h3>Attendance History</h3>

            ${logsHTML}
        `;

    } catch(error){

        attendanceResult.innerHTML =
            "Something went wrong";
    }

});