from flask import Blueprint, redirect, render_template, request, url_for
from flask_login import (
    current_user,
    login_required,
    login_user,
    logout_user
)

from app.models import User


# Création du groupe de routes d'authentification
auth = Blueprint("auth", __name__)


@auth.route("/login", methods=["GET", "POST"])
def login():
    """Affiche le formulaire et connecte l'administrateur."""

    # Si l'utilisateur est déjà connecté
    if current_user.is_authenticated:
        return redirect(url_for("auth.admin"))

    error = None

    # Traitement du formulaire
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("auth.admin"))

        error = "Identifiant ou mot de passe incorrect."

    return render_template("login.html", error=error)


@auth.route("/admin")
@login_required
def admin():
    """Affiche le tableau de bord administrateur."""
    return render_template("admin.html")


@auth.route("/logout")
@login_required
def logout():
    """Déconnecte l'administrateur."""
    logout_user()

    return redirect(url_for("auth.login"))