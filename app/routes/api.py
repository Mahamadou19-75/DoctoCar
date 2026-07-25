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