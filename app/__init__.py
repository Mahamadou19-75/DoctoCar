from flask import Flask, render_template
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

from config import Config


# Création de l'objet SQLAlchemy
db = SQLAlchemy()

# Création du gestionnaire de connexion
login_manager = LoginManager()

# Route utilisée lorsqu'un utilisateur non connecté accède à l'administration
login_manager.login_view = "auth.login"
login_manager.login_message = (
    "Veuillez vous connecter pour accéder à cette page."
)


def create_app(test_config=None):
    """Crée et configure l'application Flask."""

    # Création de l'application Flask
    app = Flask(__name__)

    # Chargement de la configuration principale
    app.config.from_object(Config)

    # Charge une configuration spéciale pendant les tests
    if test_config:
        app.config.update(test_config)

    # Connexion de SQLAlchemy à l'application
    db.init_app(app)

    # Connexion de Flask-Login à l'application
    login_manager.init_app(app)

    # Importation des modèles
    from app.models import Appointment, Service, User

    # Fonction permettant de retrouver l'utilisateur connecté
    @login_manager.user_loader
    def load_user(user_id):
        """Charge un utilisateur à partir de son identifiant."""
        return db.session.get(User, int(user_id))

    # Importation et enregistrement des routes
    from app.routes import api, auth

    app.register_blueprint(api)
    app.register_blueprint(auth)

    # Création automatique des tables
    with app.app_context():
        db.create_all()

    # Route de la page d'accueil
    @app.route("/")
    def home():
        """Affiche la page d'accueil."""
        return render_template("index.html")

    # Retourne l'application configurée
    return app