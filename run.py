from app import create_app


# Création de l'application
app = create_app()


# Lance le serveur uniquement si ce fichier est exécuté directement
if __name__ == "__main__":
    app.run(debug=True)