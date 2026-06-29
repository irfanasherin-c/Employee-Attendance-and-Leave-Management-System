// Read JWT token stored after login
const token = localStorage.getItem("token");

// If user is not logged in,
// redirect back to login page
if (!token) {

    window.location.href = "login.html";

}

//to visible name too with welcome msg when logged intoo employee dashboard

// Get logged-in employee's name.
// It was stored during login.
const name = localStorage.getItem("name");

// Update welcome message dynamically.
document.getElementById(
    "welcomeMessage"
).innerText = `Welcome, ${name} 👋`;


// Load employee dashboard statistics
async function loadDashboard() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/employee/dashboard",

            {

                headers: {

                    Authorization: `Bearer ${token}`

                }

            }

        );

        const data = await response.json();

        document.getElementById(

            "presentDays"

        ).innerText = data.present_days;

        document.getElementById(

            "lateDays"

        ).innerText = data.late_days;

        document.getElementById(

            "approvedLeaves"

        ).innerText = data.approved_leaves;

        document.getElementById(

            "pendingLeaves"

        ).innerText = data.pending_leaves;

    }

    catch (error) {

        console.error(error);

        alert("Unable to load dashboard.");

    }

}

loadDashboard();


// Logout Button
document.getElementById("logoutBtn").addEventListener(

    "click",

    function () {

        localStorage.clear();

        window.location.href = "login.html";

    }

);


// We'll implement these one by one.

// Employee Check In
async function checkIn() {

    try {

        // Code that might fail
        // (API call, database request, etc.)

        const response = await fetch(

            "http://127.0.0.1:8000/attendance/check-in",

            {

                method: "POST",

                headers: {

                    // JWT token is required because
                    // attendance APIs are protected.
                    Authorization: `Bearer ${token}`

                }

            }

        );

        const data = await response.json();

        if (response.ok) {

            alert("Check In Successful ✅");

            // Reload dashboard statistics
            loadDashboard();

        }

        else {

            alert(data.detail);

        }

    }

    catch (error) {

        // Executes only if an unexpected error occurs
        // Example:
        // • Backend server is not running
        // • Internet connection is lost
        // • Fetch request fails

        console.error(error);

        alert("Unable to connect to server.");

    }

}


// Employee Check Out
async function checkOut() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/attendance/check-out",

            {

                method: "POST",

                headers: {

                    // JWT token identifies the logged-in employee
                    Authorization: `Bearer ${token}`

                }

            }

        );

        const data = await response.json();

        if (response.ok) {

            alert("Check Out Successful ✅");

            // Reload dashboard statistics
            loadDashboard();

        }

        else {

            // Example:
            // "Already checked out."
            // "No check-in found for today."
            alert(data.detail);

        }

    }

    catch (error) {

        console.error(error);

        alert("Unable to connect to server.");

    }

}


// View Attendance History
function viewAttendance() {

    // Redirect employee to Attendance History page.

    // window.location.href is used to
    // navigate from one webpage to another.
    window.location.href = "attendance_history.html";

}


// Apply Leave
function applyLeave() {

    // Redirect employee to Apply Leave page.
    window.location.href = "apply_leave.html";

}


// View Leave History
function viewLeaveHistory() {

    // Redirect employee to Leave History page.
    window.location.href = "leave_history.html";

}