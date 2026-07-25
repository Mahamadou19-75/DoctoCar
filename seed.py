from app import create_app, db
from app.models import Service


# Création de l'application Flask
app = create_app()


# Utilisation du contexte de l'application
with app.app_context():
    # Vérifie si des services existent déjà
    if Service.query.count() == 0:
        services = [
            Service(
                name="Vidange",
                description="Remplacement de l'huile moteur et du filtre.",
                price=79.90
            ),
            Service(
                name="Pneus",
                description="Montage ou remplacement des pneus.",
                price=59.90
            ),
            Service(
                name="Freinage",
                description="Contrôle et remplacement des plaquettes de frein.",
                price=129.90
            ),
            Service(
                name="Révision",
                description="Contrôle général du véhicule.",
                price=149.90
            )
        ]

        # Ajoute tous les services dans la base
        db.session.add_all(services)

        # Enregistre les modifications
        db.session.commit()

        print("Services ajoutés avec succès.")
    else:
        print("Les services existent déjà.")