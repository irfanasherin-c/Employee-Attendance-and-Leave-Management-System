const token = localStorage.getItem("token");

if (!token) {

    window.location.href = "login.html";

}

// Get logged-in user's name from localStorage.
// We saved it during login.
const name = localStorage.getItem("name");

// Update welcome message dynamically.
document.getElementById("welcomeMessage").innerText =
    `Welcome, ${name} 👋`;

// Load dashboard statistics
async function loadDashboard() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/admin/dashboard",

            {

                headers: {

                    Authorization: `Bearer ${token}`

                }

            }

        );

        const data = await response.json();

        document.getElementById(
            "totalEmployees"
        ).innerText = data.total_employees;

        document.getElementById(
            "todayAttendance"
        ).innerText = data.today_attendance;

        document.getElementById(
            "pendingLeaves"
        ).innerText = data.pending_leaves;

    }

    catch {

        alert("Unable to load dashboard.");

    }

}

loadDashboard();


// Logout Button
document.getElementById(
    "logoutBtn"
).addEventListener(

    "click",

    function () {

        localStorage.clear();

        window.location.href = "login.html";

    }

);


// ================= Dashboard Card Navigation =================

// Redirect to Employee Management page
function goToEmployees() {

    window.location.href = "employees.html";

}

// Redirect to Attendance History page
// (Later you can replace this with an
// admin attendance report page.)
function goToAttendance() {

    window.location.href = "admin_attendance.html";

}

// Redirect to Pending Leave Requests page
function goToLeaves() {

    // Tell the Leave Requests page
    // to display only pending leaves.
    localStorage.setItem(
        "leaveFilter",
        "Pending"
    );

    window.location.href = "leave_request.html";

}
// Redirect to All Leave Requests
function goToAllLeaves() {

    // Remove any previous filter
    localStorage.removeItem(
        "leaveFilter"
    );

    window.location.href =
        "leave_request.html";

}