console.log("Register Page Loaded");

const registerForm = document.getElementById("registerForm");

const registerBtn = document.getElementById("registerBtn");

const passwordInput = document.getElementById("password");

const togglePassword = document.querySelector(".toggle-password i");

// Toggle password visibility
togglePassword.addEventListener("click", () => {
  passwordInput.type = passwordInput.type === "password" ? "text" : "password";
  togglePassword.classList.toggle("fa-eye-slash");
});

// Toast function
function showToast(message, type="success") {
  const toast = document.createElement("div");
  toast.className = `toast ${type}`;
  toast.innerText = message;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// Form submit
registerForm.addEventListener("submit", async function(event) {
  event.preventDefault();

  // Loading state
  registerBtn.disabled = true;
  registerBtn.querySelector(".spinner").style.display = "inline-block";
  registerBtn.innerHTML = `<span class="spinner"></span> Registering...`;

  const userData = {
    name: document.getElementById("name").value.trim(),
    email: document.getElementById("email").value.trim(),
    phone: document.getElementById("phone").value.trim(),
    address: document.getElementById("address").value.trim(),
    college: document.getElementById("college").value.trim(),
    branch: document.getElementById("branch").value.trim(),
    year: document.getElementById("year").value.trim(),
    password: passwordInput.value.trim()
  };

    try {

        const response = await fetch("/api/register", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(userData)
        });

        const result = await response.json();

        alert(result.message);

        if(result.success){

            window.location.href = "/login";
        }

    } catch(error){

        alert("Something went wrong");

    } finally {

        registerBtn.disabled = false;

        registerBtn.innerHTML = "Register";
    }

});