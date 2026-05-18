console.log("Login Page Loaded");

const loginForm = document.getElementById("loginForm");

const loginBtn = document.getElementById("loginBtn");

loginForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    // LOADING STATE

    loginBtn.disabled = true;

    loginBtn.innerHTML = "Logging in...";

    const loginData = {

        email: document.getElementById("email").value,

        password: document.getElementById("password").value
    };

    try {

        const response = await fetch("/api/login", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(loginData)
        });

        const result = await response.json();

        alert(result.message);

        if(result.success){

            window.location.href = "/dashboard";
        }

    } catch(error){

        alert("Something went wrong");

    } finally {

        // RESET BUTTON

        loginBtn.disabled = false;

        loginBtn.innerHTML = "Login";
    }

});