from app.models.cliente import Cliente
from app.services.logger import log_event
from app.services.unit_of_work import uow


def criar_cliente(nome: str, documento: str, email: str) -> int:
    with uow() as session:
        cliente = Cliente(nome=nome, documento=documento, email=email)
        session.add(cliente)
        session.flush()
        novo_id = cliente.id

    log_event(
        acao="criar",
        entidade="cliente",
        payload={"id": novo_id, "documento": documento, "email": email},
        usuario="system",
    )
    return novo_id
