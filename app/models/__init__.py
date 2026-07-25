from datetime import datetime, UTC

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app import db


class User(UserMixin, db.Model):
    """Représente l'administrateur du garage."""

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        """Transforme le mot de passe en version sécurisée."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Vérifie si le mot de passe saisi est correct."""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        """Affiche une représentation simple de l'utilisateur."""
        return f"<User {self.username}>"


class Service(db.Model):
    """Représente une prestation proposée par le garage."""

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    price = db.Column(db.Float, nullable=False)

    # Relation avec les rendez-vous
    appointments = db.relationship(
        "Appointment",
        back_populates="service",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        """Affiche une représentation simple du service."""
        return f"<Service {self.name}>"


class Appointment(db.Model):
    """Représente un rendez-vous pris par un client."""

    id = db.Column(db.Integer, primary_key=True)
    client_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default="en attente", nullable=False)
    created_at = db.Column(
    db.DateTime,
    default=lambda: datetime.now(UTC)
)

    # Clé étrangère vers la table Service
    service_id = db.Column(
        db.Integer,
        db.ForeignKey("service.id"),
        nullable=False
    )

    # Relation vers le service choisi
    service = db.relationship(
        "Service",
        back_populates="appointments"
    )

    def __repr__(self):
        """Affiche une représentation simple du rendez-vous."""
        return f"<Appointment {self.client_name}>"