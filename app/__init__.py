from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import Config


# Création de l'objet SQLAlchemy
db = SQLAlchemy()


def create_app():
    """Crée et configure l'application Flask."""

    # Création de l'application Flask
    app = Flask(__name__)

    # Chargement de la configuration
    app.config.from_object(Config)

    # Connexion de SQLAlchemy à l'application
    db.init_app(app)

    # Route de la page d'accueil
    @app.route("/")
    def home():
        """Affiche la page d'accueil."""
        return "<h1>Bienvenue sur DoctoCar 🚗</h1>"

    # Retourne l'application configurée
    return app