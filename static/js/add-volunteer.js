const volunteerForm =
    document.getElementById("volunteerForm");

const volunteerBtn =
    document.getElementById("volunteerBtn");

volunteerForm.addEventListener(
    "submit",
    async function(event){

        event.preventDefault();

        volunteerBtn.disabled = true;

        volunteerBtn.innerHTML =
            "Adding...";

        const volunteerData = {

            name:
                document.getElementById(
                    "volunteerName"
                ).value,

            email:
                document.getElementById(
                    "volunteerEmail"
                ).value,

            password:
                document.getElementById(
                    "volunteerPassword"
                ).value
        };

        try {

            const response = await fetch(
                "/api/admin/add-volunteer",
                {

                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body:
                        JSON.stringify(
                            volunteerData
                        )
                }
            );

            const result =
                await response.json();

            alert(result.message);

            if(result.success){

                volunteerForm.reset();
            }

        } catch(error){

            alert("Something went wrong");
        }

        finally {

            volunteerBtn.disabled = false;

            volunteerBtn.innerHTML =
                "Add Volunteer";
        }

    }
);