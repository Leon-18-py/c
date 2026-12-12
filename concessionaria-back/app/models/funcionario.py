from flask_login import UserMixin

from app.extensions import db


class Funcionario(UserMixin, db.Model):

    __tablename__ = "funcionarios"

    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(50), unique=True, nullable=False)
    senha_hash = db.Column(db.String(255), nullable=False)
