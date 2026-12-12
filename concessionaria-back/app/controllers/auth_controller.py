from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required, login_user, logout_user

from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/login")
def login():
    dados = request.get_json(silent=True) or {}
    funcionario = AuthService.autenticar(dados.get("login"), dados.get("senha"))
    login_user(funcionario)
    return jsonify({"id": funcionario.id, "login": funcionario.login})


@auth_bp.post("/logout")
@login_required
def logout():
    logout_user()
    return jsonify({"mensagem": "Logout realizado com sucesso."})


@auth_bp.get("/me")
@login_required
def me():
    return jsonify({"id": current_user.id, "login": current_user.login})
