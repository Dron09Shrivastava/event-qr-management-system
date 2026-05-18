const usersContainer =
    document.getElementById(
        "usersContainer"
    );


async function loadUsers(){

    try {

        const response = await fetch(
            "/api/admin/users"
        );

        const result =
            await response.json();

        if(!result.success){

            usersContainer.innerHTML =
                result.message;

            return;
        }

        const users = result.users;

        if(users.length === 0){

            usersContainer.innerHTML =
                "No registered users";

            return;
        }

        let usersHTML = "";

        users.forEach(user => {

usersHTML += `

<div class="participant-card">

    <div class="participant-top">

        <div class="participant-avatar">
            ${user.name.charAt(0).toUpperCase()}
        </div>

        <div class="participant-info">

            <h3>${user.name}</h3>

            <span>
                ID: ${user.participant_id}
            </span>

        </div>

    </div>

    <div class="participant-details">

        <p>
            <strong>Email:</strong>
            ${user.email}
        </p>

        <p>
            <strong>Phone:</strong>
            ${user.phone}
        </p>

        <p>
            <strong>College:</strong>
            ${user.college}
        </p>

        <p>
            <strong>Branch:</strong>
            ${user.branch}
        </p>

        <p>
            <strong>Year:</strong>
            ${user.year}
        </p>

    </div>

</div>
`;
        });

        usersContainer.innerHTML =
            usersHTML;

    } catch(error){

        usersContainer.innerHTML =
            "Something went wrong";
    }
}

loadUsers();
document
.getElementById("searchInput")
.addEventListener("input", function () {

    const value =
        this.value.toLowerCase();

    const cards =
        document.querySelectorAll(
            ".participant-card"
        );

    cards.forEach(card => {

        if(
            card.innerText
            .toLowerCase()
            .includes(value)
        ){

            card.style.display =
                "block";

        } else {

            card.style.display =
                "none";
        }
    });
});