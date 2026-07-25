// Récupération des éléments HTML
const appointmentsList = document.getElementById("appointments-list");
const adminMessage = document.getElementById("admin-message");


// Affiche un message dans le tableau de bord
function showMessage(message, type) {
    adminMessage.textContent = message;
    adminMessage.className = `form-message ${type}`;
}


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
                    <td colspan="7">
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
                <td class="actions">
                    <button
                        class="action-button confirm-button"
                        onclick="confirmAppointment(${appointment.id})"
                    >
                        Confirmer
                    </button>

                    <button
                        class="action-button edit-button"
                        onclick="editAppointment(
                            ${appointment.id},
                            '${appointment.client_name}',
                            '${appointment.phone}',
                            '${appointment.date}',
                            '${appointment.time}'
                        )"
                    >
                        Modifier
                    </button>

                    <button
                        class="action-button delete-button"
                        onclick="deleteAppointment(${appointment.id})"
                    >
                        Supprimer
                    </button>
                </td>
            `;

            appointmentsList.appendChild(row);
        });

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// Confirme un rendez-vous
async function confirmAppointment(appointmentId) {
    try {
        const response = await fetch(
            `/api/appointments/${appointmentId}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    status: "confirmé"
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.error || "Impossible de confirmer le rendez-vous."
            );
        }

        showMessage(result.message, "success");
        loadAppointments();

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// Modifie un rendez-vous
async function editAppointment(
    appointmentId,
    currentName,
    currentPhone,
    currentDate,
    currentTime
) {
    const clientName = prompt(
        "Nom du client :",
        currentName
    );

    if (clientName === null) {
        return;
    }

    const phone = prompt(
        "Téléphone :",
        currentPhone
    );

    if (phone === null) {
        return;
    }

    const date = prompt(
        "Date au format AAAA-MM-JJ :",
        currentDate
    );

    if (date === null) {
        return;
    }

    const time = prompt(
        "Heure au format HH:MM :",
        currentTime
    );

    if (time === null) {
        return;
    }

    try {
        const response = await fetch(
            `/api/appointments/${appointmentId}`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    client_name: clientName,
                    phone: phone,
                    date: date,
                    time: time
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.error || "Impossible de modifier le rendez-vous."
            );
        }

        showMessage(result.message, "success");
        loadAppointments();

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// Supprime un rendez-vous
async function deleteAppointment(appointmentId) {
    const confirmation = confirm(
        "Voulez-vous vraiment supprimer ce rendez-vous ?"
    );

    if (!confirmation) {
        return;
    }

    try {
        const response = await fetch(
            `/api/appointments/${appointmentId}`,
            {
                method: "DELETE"
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.error || "Impossible de supprimer le rendez-vous."
            );
        }

        showMessage(result.message, "success");
        loadAppointments();

    } catch (error) {
        showMessage(error.message, "error");
    }
}


// Lance le chargement au démarrage de la page
loadAppointments();