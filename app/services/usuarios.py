import hashlib

from app.models.usuario import Usuario
from app.services.logger import log_event
from app.services.unit_of_work import uow


def criar_usuario(nome: str, email: str, senha: str, perfil: str = "operador") -> int:
    senha_hash = hashlib.sha256(senha.encode()).hexdigest()
    with uow() as session:
        user = Usuario(nome=nome, email=email, senha_hash=senha_hash, perfil=perfil)
        session.add(user)
        session.flush()
        user_id = user.id

    log_event(
        acao="criar",
        entidade="usuario",
        payload={"usuario_id": user_id, "email": email, "perfil": perfil},
        usuario="system",
    )
    return user_id
