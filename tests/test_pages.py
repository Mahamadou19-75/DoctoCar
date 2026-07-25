def test_home_page(client):
    """Vérifie que la page d'accueil fonctionne."""

    response = client.get("/")

    assert response.status_code == 200
    assert "DoctoCar" in response.get_data(as_text=True)


def test_admin_page_is_protected(client):
    """Vérifie que l'administration exige une connexion."""

    response = client.get("/admin")

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_login_page(client):
    """Vérifie que la page de connexion fonctionne."""

    response = client.get("/login")

    assert response.status_code == 200
    assert "Connexion à DoctoCar" in response.get_data(as_text=True)


def test_admin_login(client):
    """Vérifie que l'administrateur peut se connecter."""

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": "Test123!"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert "Tableau de bord administrateur" in response.get_data(
        as_text=True
    )