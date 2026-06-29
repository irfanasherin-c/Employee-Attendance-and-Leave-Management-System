// Get JWT token stored after login
const token = localStorage.getItem("token");

// Protect this page
if (!token) {

    window.location.href = "login.html";

}

// Load attendance records
async function loadAttendance() {

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/attendance/history",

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

        // If there are no attendance records,
        // show a friendly message instead
        // of displaying an empty table.
        if (attendance.length === 0) {

            table.innerHTML = `

            <tr>

                <td
                    colspan="4"
                    class="text-center">

                    No attendance history found.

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

        alert("Unable to load attendance history.");

    }

}

loadAttendance();