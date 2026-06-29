// Get JWT token
const token = localStorage.getItem("token");

// Protect page
if (!token) {

    window.location.href = "login.html";

}

// Load Leave History
async function loadLeaveHistory() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/leave/history",

            {

                headers: {

                    Authorization: `Bearer ${token}`

                }

            }

        );

        const leaves = await response.json();

        const table = document.getElementById(
            "leaveHistoryTable"
        );

        table.innerHTML = "";

        // If there are no leave requests,
        // show a friendly message instead
        // of displaying an empty table.
        if (leaves.length === 0) {

            table.innerHTML = `

            <tr>

                <td
                    colspan="3"
                    class="text-center">

                    No leave history found.

                </td>

            </tr>

            `;

            return;

        }

        leaves.forEach(leave => {

            // Display different badge colors
            // based on leave status

            let badge = "";

            if (leave.status === "Pending") {

                badge =
                '<span class="badge bg-warning text-dark">Pending</span>';

            }

            else if (leave.status === "Approved") {

                badge =
                '<span class="badge bg-success">Approved</span>';

            }

            else {

                badge =
                '<span class="badge bg-danger">Rejected</span>';

            }

            table.innerHTML += `

            <tr>

                <td>${leave.leave_date}</td>

                <td>${leave.reason}</td>

                <td>${badge}</td>

            </tr>

            `;

        });

    }

    catch (error) {

        console.error(error);

        alert("Unable to load leave history.");

    }

}

loadLeaveHistory();