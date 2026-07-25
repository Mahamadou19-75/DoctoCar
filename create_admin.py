from app import create_app, db
from app.models import User


# Création de l'application Flask
app = create_app()


with app.app_context():
    # Vérifie si le compte existe déjà
    admin = User.query.filter_by(username="admin").first()

    if admin:
        print("Le compte administrateur existe déjà.")

    else:
        # Création du compte administrateur
        admin = User(username="admin")

        # Le mot de passe est transformé en version sécurisée
        admin.set_password("DoctoCar2026!")

        db.session.add(admin)
        db.session.commit()

        print("Compte administrateur créé avec succès.")