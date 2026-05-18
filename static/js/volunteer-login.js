const volunteerLoginForm =
    document.getElementById(
        "volunteerLoginForm"
    );

const volunteerLoginBtn =
    document.getElementById(
        "volunteerLoginBtn"
    );

volunteerLoginForm.addEventListener(
    "submit",
    async function(event){

        event.preventDefault();

        volunteerLoginBtn.disabled = true;

        volunteerLoginBtn.innerHTML =
            "Logging in...";

        const loginData = {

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
                "/api/volunteer/login",
                {

                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body:
                        JSON.stringify(
                            loginData
                        )
                }
            );

            const result =
                await response.json();

            alert(result.message);

            if(result.success){

                window.location.href =
                    "/volunteer/dashboard";
            }

        } catch(error){

            alert("Something went wrong");
        }

        finally {

            volunteerLoginBtn.disabled = false;

            volunteerLoginBtn.innerHTML =
                "Login";
        }

    }
);