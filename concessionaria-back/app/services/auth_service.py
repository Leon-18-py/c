from werkzeug.security import check_password_hash, generate_password_hash

from app.models import Funcionario
from app.repositories.funcionario_repository import FuncionarioRepository
from app.utils.exceptions import ConflitoErro, NaoAutorizadoErro
from app.utils.validators import validar_texto_obrigatorio


class AuthService:
    @staticmethod
    def criar_funcionario(login, senha):
        login = validar_texto_obrigatorio(login, "login")
        senha = validar_texto_obrigatorio(senha, "senha")
        if FuncionarioRepository.buscar_por_login(login):
            raise ConflitoErro("Login já cadastrado.")
        funcionario = Funcionario(login=login, senha_hash=generate_password_hash(senha))
        FuncionarioRepository.adicionar(funcionario)
        FuncionarioRepository.commit()
        return funcionario

    @staticmethod
    def autenticar(login, senha):
        funcionario = FuncionarioRepository.buscar_por_login(str(login or ""))
        if not funcionario or not check_password_hash(funcionario.senha_hash, str(senha or "")):
            raise NaoAutorizadoErro("Login ou senha inválidos.")
        return funcionario
