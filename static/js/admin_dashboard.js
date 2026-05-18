console.log("Admin Dashboard Loaded");

// Sidebar toggle for mobile
const sidebar = document.querySelector(".sidebar");
const toggleBtn = document.createElement("button");
toggleBtn.className = "sidebar-toggle";
toggleBtn.innerHTML = "☰"; // hamburger icon
document.body.insertBefore(toggleBtn, document.body.firstChild);

toggleBtn.addEventListener("click", () => {
  sidebar.classList.toggle("open");
});

// Example: dynamically update stats (replace with backend API calls)
async function loadStats() {
  try {
    const response = await fetch("/api/admin/stats");
    const data = await response.json();

    document.getElementById("participants-count").innerText = data.participants || "0";
    document.getElementById("volunteers-count").innerText = data.volunteers || "0";
    document.getElementById("logs-count").innerText = data.logs || "0";
  } catch (error) {
    console.error("Failed to load stats:", error);
  }
}

// Toast notifications
function showToast(message, type="success") {
  const toast = document.createElement("div");
  toast.className = `toast ${type}`;
  toast.innerText = message;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// Quick action feedback
document.querySelectorAll(".action-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    showToast(`Navigating to ${btn.innerText}...`, "success");
  });
});

// Initialize
loadStats();
