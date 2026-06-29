// JWT token stored after login
const token = localStorage.getItem("token");

// Protect page
if (!token) {

    window.location.href = "login.html";

}

// Apply Leave
async function applyLeave() {

    const leaveDate = document.getElementById("leaveDate").value;

    const reason = document.getElementById("reason").value;

    // Basic validation
    if (!leaveDate || !reason) {

        alert("Please fill all fields.");

        return;

    }

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/leave/apply",

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json",

                    Authorization: `Bearer ${token}`

                },

                body: JSON.stringify({

                    leave_date: leaveDate,

                    reason: reason

                })

            }

        );

        const data = await response.json();

        if (response.ok) {

            alert("Leave applied successfully.");

            // Clear form after successful submission
            document.getElementById("leaveDate").value = "";

            document.getElementById("reason").value = "";

        }

        else {

            alert(data.detail);

        }

    }

    catch (error) {

        console.error(error);

        alert("Unable to connect to server.");

    }

}