const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "login.html";
}

// Load Employees
async function loadEmployees() {

    const response = await fetch(
        "http://127.0.0.1:8000/admin/employees",
        {
            headers: {
                Authorization: `Bearer ${token}`
            }
        }
    );

    const employees = await response.json();

    const table = document.getElementById("employeeTable");

    table.innerHTML = "";

    employees.forEach(employee => {

        table.innerHTML += `
        <tr>

            <td>${employee.name}</td>

            <td>${employee.email}</td>

            <td>${employee.role}</td>

            <td>

                <button
                    class="btn btn-warning btn-sm"
                    onclick="editEmployee(
                        '${employee.id}',
                        '${employee.name}',
                        '${employee.email}',
                        '${employee.role}'
                    )">

                    Edit

                </button>

                <button
                    class="btn btn-danger btn-sm"
                    onclick="deleteEmployee('${employee.id}')">

                    Delete

                </button>

            </td>

        </tr>
        `;

    });

}

loadEmployees();


// Delete Employee
async function deleteEmployee(id) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this employee?"
    );

    if (!confirmDelete) {
        return;
    }

    const response = await fetch(
        `http://127.0.0.1:8000/admin/employee/${id}`,
        {
            method: "DELETE",

            headers: {
                Authorization: `Bearer ${token}`
            }
        }
    );

    if (response.ok) {

        alert("Employee deleted successfully.");

        loadEmployees();

    } else {

        const data = await response.json();

        alert(data.detail || "Failed to delete employee.");

    }

}


// Add / Update Employee
async function addEmployee() {

    const id = document.getElementById("employeeId").value;

    const name = document.getElementById("name").value;

    const email = document.getElementById("email").value;

    const password = document.getElementById("password").value;

    const role = document.getElementById("role").value;

    // If employeeId exists, update the employee.
    // Otherwise register a new employee.
    const url = id
        ? `http://127.0.0.1:8000/admin/employee/${id}`
        : "http://127.0.0.1:8000/admin/register-employee";

    const method = id ? "PUT" : "POST";

    const response = await fetch(
        url,
        {
            method: method,

            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`
            },

            body: JSON.stringify({

                name,

                email,

                password,

                role

            })

        }
    );

    const data = await response.json();

    if (response.ok) {

        alert(
            id
                ? "Employee updated successfully."
                : "Employee added successfully."
        );

        // Clear form after successful add/update.
        document.getElementById("employeeId").value = "";

        document.getElementById("name").value = "";

        document.getElementById("email").value = "";

        document.getElementById("password").value = "";

        document.getElementById("role").value = "employee";

        bootstrap.Modal.getInstance(
            document.getElementById("addEmployeeModal")
        ).hide();

        loadEmployees();

    } else {

        alert(data.detail || "Something went wrong.");

    }

}


// Edit Employee
function editEmployee(

    id,

    name,

    email,

    role

) {

    document.getElementById("employeeId").value = id;

    document.getElementById("name").value = name;

    document.getElementById("email").value = email;

    // Password is not loaded for security reasons.
    // Admin should enter a new password only if needed.
    document.getElementById("password").value = "";

    document.getElementById("role").value = role;

    new bootstrap.Modal(

        document.getElementById("addEmployeeModal")

    ).show();

}