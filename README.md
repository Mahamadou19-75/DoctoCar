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


## Diagramme d’architecture

```mermaid
flowchart TD
    A[Utilisateur] --> B[Frontend]
    B --> C[HTML CSS JavaScript]
    C --> D[Fetch API]
    D --> E[Backend Flask]
    E --> F[SQLAlchemy]
    F --> G[Base de données SQLite]
```

## Diagramme d’architecture

```mermaid
flowchart TD
    A[Utilisateur] --> B[Frontend]
    B --> C[HTML CSS JavaScript]
    C --> D[Fetch API]
    D --> E[Backend Flask]
    E --> F[SQLAlchemy]
    F --> G[Base de données SQLite]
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



L’application est accessible à l’adresse :

http://127.0.0.1:5000

L’espace administrateur est accessible à l’adresse :

http://127.0.0.1:5000/admin