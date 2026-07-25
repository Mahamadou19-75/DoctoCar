import os


class Config:
    """Configuration générale de l'application."""

    # Clé utilisée par Flask pour sécuriser les sessions
    SECRET_KEY = os.environ.get("SECRET_KEY", "doctocar-dev-key")

    # Chemin vers la base de données SQLite
    SQLALCHEMY_DATABASE_URI = "sqlite:///doctocar.db"

    # Désactive les notifications inutiles de SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False