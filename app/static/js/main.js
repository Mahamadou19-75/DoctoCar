// Récupère les éléments HTML nécessaires
const servicesList = document.getElementById("services-list");
const serviceSelect = document.getElementById("service");
const appointmentForm = document.getElementById("appointment-form");
const formMessage = document.getElementById("form-message");


// Charge les services depuis l'API
async function loadServices() {
    try {
        const response = await fetch("/api/services");

        if (!response.ok) {
            throw new Error("Impossible de charger les services.");
        }

        const services = await response.json();

        servicesList.innerHTML = "";

        services.forEach((service) => {
            // Création de la carte visible sur la page
            const card = document.createElement("article");

            card.className = "service-card";

            card.innerHTML = `
                <h3>${service.name}</h3>
                <p>${service.description}</p>
                <span class="price">
                    ${service.price.toFixed(2)} €
                </span>
            `;

            servicesList.appendChild(card);

            // Ajout du service dans la liste du formulaire
            const option = document.createElement("option");

            option.value = service.id;
            option.textContent = service.name;

            serviceSelect.appendChild(option);
        });
    } catch (error) {
        servicesList.innerHTML = `
            <p class="error">${error.message}</p>
        `;
    }
}


// Envoie le formulaire de rendez-vous vers l'API
appointmentForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const appointmentData = {
        client_name: document.getElementById("client-name").value,
        phone: document.getElementById("phone").value,
        service_id: Number(serviceSelect.value),
        date: document.getElementById("date").value,
        time: document.getElementById("time").value
    };

    try {
        const response = await fetch("/api/appointments", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(appointmentData)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Une erreur est survenue.");
        }

        formMessage.textContent = result.message;
        formMessage.className = "form-message success";

        appointmentForm.reset();
    } catch (error) {
        formMessage.textContent = error.message;
        formMessage.className = "form-message error";
    }
});


// Charge les services au démarrage de la page
loadServices();