console.log("Admin Login Loaded");

const adminLoginForm =
    document.getElementById("adminLoginForm");

const adminLoginBtn =
    document.getElementById("adminLoginBtn");

adminLoginForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    // LOADING STATE

    adminLoginBtn.disabled = true;

    adminLoginBtn.innerHTML = "Logging in...";

    const adminData = {

        email:
            document.getElementById("adminEmail").value,

        password:
            document.getElementById("adminPassword").value
    };

    try {

        const response = await fetch(
            "/api/admin/login",
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(adminData)
            }
        );

        const result = await response.json();

        alert(result.message);

        if(result.success){

            window.location.href =
                "/admin/dashboard";
        }

    } catch(error){

        alert("Something went wrong");
    }

    finally {

        adminLoginBtn.disabled = false;

        adminLoginBtn.innerHTML = "Login";
    }

});