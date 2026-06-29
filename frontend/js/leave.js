const token = localStorage.getItem("token");

if (!token) {

    window.location.href = "login.html";

}

// Load all leave requests
async function loadLeaves() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/admin/leaves",

            {

                headers: {

                    Authorization: `Bearer ${token}`

                }

            }

        );

        const leaves = await response.json();

        const table = document.getElementById("leaveTable");

        // Get page title
        const pageTitle = document.getElementById(
            "pageTitle"
        );

        // Check whether the page should display
        // all leave requests or only pending ones.
        const filter = localStorage.getItem(
            "leaveFilter"
        );

        // Change page title based on filter
        if (filter === "Pending") {

            pageTitle.innerText =
                "Pending Leave Requests";

        }

        else {

            pageTitle.innerText =
                "All Leave Requests";

        }

        // If filter exists, keep only matching leaves.
        const filteredLeaves = filter
            ? leaves.filter(
                leave => leave.status === filter
            )
            : leaves;

        table.innerHTML = "";

        // If there are no leave requests,
        // display a friendly message instead of an empty table.
        if (filteredLeaves.length === 0) {

            table.innerHTML = `

            <tr>

                <td
                    colspan="5"
                    class="text-center">

                    No leave requests found.

                </td>

            </tr>

            `;

            return;

        }

        filteredLeaves.forEach(leave => {

            table.innerHTML += `

            <tr>

                <td>${leave.employee.name}</td>

                <td>${leave.leave_date}</td>

                <td>${leave.reason}</td>

                <td>${leave.status}</td>

                <td>

                    <!-- d-grid arranges buttons vertically.
                         gap-2 adds equal spacing between them. -->
                    <div class="d-grid gap-2">

                        <button
                            class="btn btn-success btn-sm"
                            onclick="approveLeave('${leave.id}')"
                            ${leave.status === "Approved" ? "disabled" : ""}>

                            ✔ Approve

                        </button>

                        <button
                            class="btn btn-danger btn-sm"
                            onclick="rejectLeave('${leave.id}')"
                            ${leave.status === "Rejected" ? "disabled" : ""}>

                            ✖ Reject

                        </button>

                    </div>

                </td>

            </tr>

            `;

        });

    }

    catch (error) {

        console.error(error);

        alert("Unable to load leave requests.");

    }

}

loadLeaves();


// Approve Leave Request
async function approveLeave(id) {

    const response = await fetch(

        `http://127.0.0.1:8000/admin/leave/${id}/approve`,

        {

            method: "PUT",

            headers: {

                // JWT token is required because this is an admin API
                Authorization: `Bearer ${token}`

            }

        }

    );

    if (response.ok) {

        alert("Leave approved successfully.");

        // Reload table so the updated status appears immediately
        loadLeaves();

    }

    else {

        const data = await response.json();

        alert(data.detail || "Unable to approve leave.");

    }

}


// Reject Leave Request
async function rejectLeave(id) {

    const response = await fetch(

        `http://127.0.0.1:8000/admin/leave/${id}/reject`,

        {

            method: "PUT",

            headers: {

                Authorization: `Bearer ${token}`

            }

        }

    );

    if (response.ok) {

        alert("Leave rejected successfully.");

        loadLeaves();

    }

    else {

        const data = await response.json();

        alert(data.detail || "Unable to reject leave.");

    }

}