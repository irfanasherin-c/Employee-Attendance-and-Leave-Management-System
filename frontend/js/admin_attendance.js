// Get JWT token
const token = localStorage.getItem("token");

// Protect page
if (!token) {

    window.location.href = "login.html";

}

// Load today's attendance
async function loadAttendance() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/attendance/admin/today",

            {

                headers: {

                    Authorization: `Bearer ${token}`

                }

            }

        );

        const attendance = await response.json();

        const table = document.getElementById(
            "attendanceTable"
        );

        table.innerHTML = "";

        // If nobody has checked in today,
        // display a friendly message.
        if (attendance.length === 0) {

            table.innerHTML = `

            <tr>

                <td
                    colspan="5"
                    class="text-center">

                    No attendance found for today.

                </td>

            </tr>

            `;

            return;

        }

        attendance.forEach(record => {

            // Display different badge colors
            // based on attendance status.
            let badge = "";

            if (record.status === "Present") {

                badge =
                '<span class="badge bg-success">Present</span>';

            }

            else {

                badge =
                '<span class="badge bg-warning text-dark">Late</span>';

            }

            table.innerHTML += `

            <tr>

                <td>${record.employee.name}</td>

                <td>${record.attendance_date}</td>

                <td>${record.check_in ?? "-"}</td>

                <td>${record.check_out ?? "-"}</td>

                <td>${badge}</td>

            </tr>

            `;

        });

    }

    catch (error) {

        console.error(error);

        alert("Unable to load attendance.");

    }

}

loadAttendance();