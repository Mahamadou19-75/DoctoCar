import pytest

from app import create_app, db
from app.models import Service, User


@pytest.fixture()
def app():
    """Crée une application spéciale pour les tests."""

    test_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SECRET_KEY": "test-secret-key"
    })

    with test_app.app_context():
        # Recréation d'une base vide avant chaque test
        db.drop_all()
        db.create_all()

        # Ajout d'un service de test
        service = Service(
            name="Vidange",
            description="Remplacement de l'huile moteur.",
            price=79.90
        )

        # Ajout d'un administrateur de test
        admin = User(username="admin")
        admin.set_password("Test123!")

        db.session.add(service)
        db.session.add(admin)
        db.session.commit()

        yield test_app

        # Nettoyage après le test
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    """Retourne un client permettant de tester les routes."""
    return app.test_client()