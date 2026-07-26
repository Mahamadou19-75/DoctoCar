# DoctoCar

DoctoCar est une application web qui simplifie la prise de rendez-vous auprès des garages automobiles.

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

DoctoCar utilise une architecture composée de plusieurs éléments :

```text
Utilisateur
    |
    v
Frontend HTML / CSS / JavaScript
    |
    v
Fetch API
    |
    v
Backend Flask
    |
    v
SQLAlchemy
    |
    v
Base de données SQLite
```

Le frontend affiche les pages et récupère les actions de l’utilisateur.

JavaScript utilise `fetch` pour envoyer des requêtes HTTP vers l’API Flask.

Flask traite les requêtes et communique avec la base de données grâce à SQLAlchemy.

## Diagramme d’architecture

```mermaid
flowchart TD
    A[Utilisateur] --> B[Frontend HTML CSS JavaScript]
    B --> C[Fetch API]
    C --> D[Backend Flask]
    D --> E[SQLAlchemy]
    E --> F[Base de données SQLite]
```

## Diagramme de la base de données

```mermaid
erDiagram
    SERVICE ||--o{ APPOINTMENT : possède

    USER {
        int id PK
        string username
        string password_hash
    }

    SERVICE {
        int id PK
        string name
        string description
        float price
    }

    APPOINTMENT {
        int id PK
        string client_name
        string phone
        date appointment_date
        time appointment_time
        string status
        datetime created_at
        int service_id FK
    }
```

La table `Service` contient les prestations proposées par le garage.

La table `Appointment` contient les rendez-vous pris par les clients.

Un service peut être associé à plusieurs rendez-vous, tandis qu’un rendez-vous est associé à un seul service.

La table `User` sert à sécuriser l’accès à l’espace administrateur.

## Structure du projet

```text
doctocar/
|
├── app/
│   ├── models/
│   │   └── __init__.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── api.py
│   │   └── auth.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       ├── admin.js
│   │       └── main.js
│   ├── templates/
│   │   ├── admin.html
│   │   ├── index.html
│   │   └── login.html
│   └── __init__.py
|
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   └── test_pages.py
|
├── config.py
├── create_admin.py
├── pytest.ini
├── requirements.txt
├── run.py
├── seed.py
└── README.md
```

## API

L’application utilise une API interne Flask pour gérer les services et les rendez-vous.

Principales routes :

```text
GET    /api/services
GET    /api/appointments
POST   /api/appointments
PUT    /api/appointments/<id>
DELETE /api/appointments/<id>
```

## Installation et exécution

```bash
git clone https://github.com/Mahamadou19-75/DoctoCar.git
cd DoctoCar

python -m venv venv
source venv/Scripts/activate

pip install -r requirements.txt
python seed.py
python create_admin.py
python run.py
```

L’application est accessible à l’adresse :

```text
http://127.0.0.1:5000
```

L’espace administrateur est accessible à l’adresse :

```text
http://127.0.0.1:5000/admin
```

## Tests

Pour lancer les tests automatiques :

```bash
python -m pytest -v
```

Résultat actuel :

```text
10 tests réussis
```

Les tests vérifient notamment :

- la page d’accueil ;
- la page de connexion ;
- la protection de l’espace administrateur ;
- la connexion administrateur ;
- la récupération des services ;
- la création d’un rendez-vous ;
- la modification d’un rendez-vous ;
- la suppression d’un rendez-vous ;
- la validation des champs obligatoires.

## Sécurité

Les mesures de sécurité présentes sont :

- accès administrateur protégé avec Flask-Login ;
- mot de passe enregistré sous forme de hash ;
- validation des données reçues par l’API ;
- utilisation d’une clé secrète Flask ;
- base SQLite exclue de Git grâce au fichier `.gitignore`.

## Améliorations possibles

- remplacer SQLite par PostgreSQL ;
- empêcher les doubles réservations ;
- ajouter une protection CSRF ;
- envoyer des confirmations par e-mail ;
- permettre au client d’annuler son rendez-vous ;
- gérer plusieurs garages et plusieurs administrateurs ;
- déployer l’application en ligne.

## Auteur

**Mahamadou Diarra**

Projet portfolio réalisé dans le cadre de la formation Holberton School.