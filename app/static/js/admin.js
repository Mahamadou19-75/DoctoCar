// Récupération des éléments HTML
const appointmentsList = document.getElementById("appointments-list");
const adminMessage = document.getElementById("admin-message");


// Charge les rendez-vous depuis l'API
async function loadAppointments() {
    try {
        const response = await fetch("/api/appointments");

        if (!response.ok) {
            throw new Error(
                "Impossible de récupérer les rendez-vous."
            );
        }

        const appointments = await response.json();

        appointmentsList.innerHTML = "";

        // Vérifie si aucun rendez-vous n'existe
        if (appointments.length === 0) {
            appointmentsList.innerHTML = `
                <tr>
                    <td colspan="6">
                        Aucun rendez-vous enregistré.
                    </td>
                </tr>
            `;

            return;
        }

        // Affiche chaque rendez-vous dans le tableau
        appointments.forEach((appointment) => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${appointment.client_name}</td>
                <td>${appointment.phone}</td>
                <td>${appointment.service_name}</td>
                <td>${appointment.date}</td>
                <td>${appointment.time}</td>
                <td>
                    <span class="status">
                        ${appointment.status}
                    </span>
                </td>
            `;

            appointmentsList.appendChild(row);
        });

    } catch (error) {
        adminMessage.textContent = error.message;
        adminMessage.className = "form-message error";
    }
}


// Lance le chargement au démarrage de la page
loadAppointments();