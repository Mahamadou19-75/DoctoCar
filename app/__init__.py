from flask import Flask, render_template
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

    # Importation et enregistrement des routes API
    from app.routes import api
    app.register_blueprint(api)

    # Importation des modèles
    from app.models import Appointment, Service, User

    # Création automatique des tables
    with app.app_context():
        db.create_all()

    # Route de la page d'accueil
    @app.route("/")
    def home():
        """Affiche la page d'accueil."""
        return render_template("index.html")

    # Route du tableau de bord administrateur
    @app.route("/admin")
    def admin():
        """Affiche le tableau de bord administrateur."""
        return render_template("admin.html")

    # Retourne l'application configurée
    return app