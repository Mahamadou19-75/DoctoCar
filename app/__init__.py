from flask import Flask


def create_app():
    """Crée et configure l'application Flask."""

    # Création de l'application Flask
    app = Flask(__name__)

    # Route de la page d'accueil
    @app.route("/")
    def home():
        """Affiche la page d'accueil."""
        return "<h1>Bienvenue sur DoctoCar 🚗</h1>"

    # Retourne l'application configurée
    return app