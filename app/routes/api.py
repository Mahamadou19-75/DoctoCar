from datetime import datetime

from flask import Blueprint, jsonify, request

from app import db
from app.models import Appointment, Service


# Création du groupe de routes API
api = Blueprint("api", __name__, url_prefix="/api")


@api.route("/services", methods=["GET"])
def get_services():
    """Retourne la liste des services du garage."""

    services = Service.query.all()
    result = []

    for service in services:
        result.append({
            "id": service.id,
            "name": service.name,
            "description": service.description,
            "price": service.price
        })

    return jsonify(result), 200


@api.route("/appointments", methods=["GET"])
def get_appointments():
    """Retourne la liste des rendez-vous."""

    appointments = Appointment.query.all()
    result = []

    for appointment in appointments:
        result.append({
            "id": appointment.id,
            "client_name": appointment.client_name,
            "phone": appointment.phone,
            "date": appointment.appointment_date.isoformat(),
            "time": appointment.appointment_time.strftime("%H:%M"),
            "status": appointment.status,
            "service_id": appointment.service_id,
            "service_name": appointment.service.name
        })

    return jsonify(result), 200


@api.route("/appointments", methods=["POST"])
def create_appointment():
    """Crée un nouveau rendez-vous."""

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Aucune donnée reçue."
        }), 400

    required_fields = [
        "client_name",
        "phone",
        "date",
        "time",
        "service_id"
    ]

    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({
                "error": f"Le champ {field} est obligatoire."
            }), 400

    service = db.session.get(Service, data["service_id"])

    if service is None:
        return jsonify({
            "error": "Le service demandé n'existe pas."
        }), 404

    try:
        appointment_date = datetime.strptime(
            data["date"],
            "%Y-%m-%d"
        ).date()

        appointment_time = datetime.strptime(
            data["time"],
            "%H:%M"
        ).time()

    except ValueError:
        return jsonify({
            "error": "La date ou l'heure est invalide."
        }), 400

    appointment = Appointment(
        client_name=data["client_name"],
        phone=data["phone"],
        appointment_date=appointment_date,
        appointment_time=appointment_time,
        service_id=data["service_id"]
    )

    db.session.add(appointment)
    db.session.commit()

    return jsonify({
        "message": "Rendez-vous créé avec succès.",
        "appointment_id": appointment.id
    }), 201


@api.route("/appointments/<int:appointment_id>", methods=["PUT"])
def update_appointment(appointment_id):
    """Modifie un rendez-vous existant."""

    appointment = db.session.get(Appointment, appointment_id)

    if appointment is None:
        return jsonify({
            "error": "Rendez-vous introuvable."
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Aucune donnée reçue."
        }), 400

    if "client_name" in data and data["client_name"]:
        appointment.client_name = data["client_name"]

    if "phone" in data and data["phone"]:
        appointment.phone = data["phone"]

    if "status" in data and data["status"]:
        appointment.status = data["status"]

    if "service_id" in data:
        service = db.session.get(Service, data["service_id"])

        if service is None:
            return jsonify({
                "error": "Le service demandé n'existe pas."
            }), 404

        appointment.service_id = data["service_id"]

    if "date" in data and data["date"]:
        try:
            appointment.appointment_date = datetime.strptime(
                data["date"],
                "%Y-%m-%d"
            ).date()

        except ValueError:
            return jsonify({
                "error": "La date est invalide."
            }), 400

    if "time" in data and data["time"]:
        try:
            appointment.appointment_time = datetime.strptime(
                data["time"],
                "%H:%M"
            ).time()

        except ValueError:
            return jsonify({
                "error": "L'heure est invalide."
            }), 400

    db.session.commit()

    return jsonify({
        "message": "Rendez-vous modifié avec succès."
    }), 200


@api.route("/appointments/<int:appointment_id>", methods=["DELETE"])
def delete_appointment(appointment_id):
    """Supprime un rendez-vous."""

    appointment = db.session.get(Appointment, appointment_id)

    if appointment is None:
        return jsonify({
            "error": "Rendez-vous introuvable."
        }), 404

    db.session.delete(appointment)
    db.session.commit()

    return jsonify({
        "message": "Rendez-vous supprimé avec succès."
    }), 200