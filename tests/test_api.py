def test_get_services(client):
    """Vérifie la récupération des services."""

    response = client.get("/api/services")
    data = response.get_json()

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["name"] == "Vidange"


def test_get_empty_appointments(client):
    """Vérifie que la liste des rendez-vous est vide au départ."""

    response = client.get("/api/appointments")
    data = response.get_json()

    assert response.status_code == 200
    assert data == []


def test_create_appointment(client):
    """Vérifie la création d'un rendez-vous."""

    response = client.post(
        "/api/appointments",
        json={
            "client_name": "Mahamadou Diarra",
            "phone": "0612345678",
            "date": "2026-07-29",
            "time": "10:30",
            "service_id": 1
        }
    )

    data = response.get_json()

    assert response.status_code == 201
    assert data["appointment_id"] == 1
    assert "créé avec succès" in data["message"]


def test_create_appointment_with_missing_field(client):
    """Vérifie le refus d'un formulaire incomplet."""

    response = client.post(
        "/api/appointments",
        json={
            "client_name": "Mahamadou Diarra",
            "phone": "0612345678"
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert "obligatoire" in data["error"]


def test_update_appointment(client):
    """Vérifie la modification d'un rendez-vous."""

    create_response = client.post(
        "/api/appointments",
        json={
            "client_name": "Mahamadou Diarra",
            "phone": "0612345678",
            "date": "2026-07-29",
            "time": "10:30",
            "service_id": 1
        }
    )

    appointment_id = create_response.get_json()["appointment_id"]

    update_response = client.put(
        f"/api/appointments/{appointment_id}",
        json={
            "status": "confirmé"
        }
    )

    assert update_response.status_code == 200
    assert "modifié avec succès" in update_response.get_json()["message"]


def test_delete_appointment(client):
    """Vérifie la suppression d'un rendez-vous."""

    create_response = client.post(
        "/api/appointments",
        json={
            "client_name": "Client Test",
            "phone": "0600000000",
            "date": "2026-07-29",
            "time": "14:00",
            "service_id": 1
        }
    )

    appointment_id = create_response.get_json()["appointment_id"]

    delete_response = client.delete(
        f"/api/appointments/{appointment_id}"
    )

    assert delete_response.status_code == 200
    assert "supprimé avec succès" in delete_response.get_json()["message"]