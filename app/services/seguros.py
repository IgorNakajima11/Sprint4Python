from app.models.seguro import Seguro
from app.services.logger import log_event
from app.services.unit_of_work import uow


def criar_seguro(nome: str, cobertura: str, premio_base: float) -> int:
    with uow() as session:
        seguro = Seguro(nome=nome, cobertura=cobertura, premio_base=premio_base)
        session.add(seguro)
        session.flush()
        seguro_id = seguro.id

    log_event(
        acao="criar",
        entidade="seguro",
        payload={"seguro_id": seguro_id, "nome": nome},
        usuario="system",
    )
    return seguro_id
