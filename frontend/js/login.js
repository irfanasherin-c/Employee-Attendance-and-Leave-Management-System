const form = document.getElementById("loginForm");

const message = document.getElementById("message");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const email = document.getElementById("email").value;

    const password = document.getElementById("password").value;

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/auth/login",
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    email,

                    password

                })

            }
        );

        const data = await response.json();

        if (response.ok) {

            localStorage.setItem(
                "token",
                data.token
            );

            localStorage.setItem(
                "role",
                data.role
            );
              localStorage.setItem(
                "name",
                data.name
            );

            if (data.role === "admin") {

                window.location.href =
                    "admin_dashboard.html";

            }

            else {

                window.location.href =
                    "employee_dashboard.html";

            }

        }

        else {

            message.innerText = data.detail;

        }

    }

    catch (error) {

        message.innerText =
            "Unable to connect to server.";

    }

});