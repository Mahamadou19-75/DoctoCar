# DoctoCar

DoctoCar est une application web permettant de simplifier la prise de rendez-vous auprès des garages automobiles.

Le client peut consulter les prestations proposées et envoyer une demande de rendez-vous. Le garagiste dispose d’un espace administrateur sécurisé pour consulter, confirmer, modifier ou supprimer les rendez-vous.

## Fonctionnalités

### Côté client

- Consulter les prestations proposées
- Choisir un service
- Choisir une date et une heure
- Envoyer une demande de rendez-vous
- Recevoir une confirmation après l’enregistrement

### Côté administrateur

- Se connecter à un espace sécurisé
- Consulter les rendez-vous
- Confirmer un rendez-vous
- Modifier les informations d’un rendez-vous
- Supprimer un rendez-vous
- Se déconnecter

## Technologies utilisées

### Frontend

- HTML5
- CSS3
- JavaScript
- Fetch API

### Backend

- Python
- Flask
- Flask-Login
- Flask-SQLAlchemy

### Base de données

- SQLite
- SQLAlchemy

### Tests et versionnement

- Pytest
- Git
- GitHub

## Architecture de l’application

DoctoCar utilise une architecture organisée en plusieurs composants :

https://github.com/Mahamadou19-75/DoctoCar.git

```text
Navigateur
    |
    v
Frontend HTML / CSS / JavaScript
    |
    v
API Flask
    |
    v
SQLAlchemy
    |
    v
Base de données SQLite



L’application est accessible à l’adresse :

http://127.0.0.1:5000

L’espace administrateur est accessible à l’adresse :

http://127.0.0.1:5000/admin