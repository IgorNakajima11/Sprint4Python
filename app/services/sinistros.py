from datetime import date

from app.models.apolice import Apolice
from app.models.sinistro import Sinistro
from app.services.logger import log_event
from app.services.unit_of_work import uow


def abrir_sinistro(apolice_id: int, descricao: str, valor_estimado: float) -> int:
    with uow() as session:
        apolice = session.get(Apolice, apolice_id)
        if not apolice:
            raise ValueError("Apólice não encontrada.")
        if apolice.status != "emitida":
            raise ValueError("Somente apólices emitidas podem gerar sinistro.")

        sinistro = Sinistro(
            apolice_id=apolice_id,
            data_abertura=date.today(),
            descricao=descricao,
            valor_estimado=valor_estimado,
            status="aberto",
        )
        session.add(sinistro)
        session.flush()
        sinistro_id = sinistro.id

    log_event(
        acao="abrir",
        entidade="sinistro",
        payload={
            "sinistro_id": sinistro_id,
            "apolice_id": apolice_id,
            "descricao": descricao,
            "valor_estimado": float(valor_estimado),
        },
        usuario="system",
    )
    return sinistro_id


def fechar_sinistro(sinistro_id: int):
    with uow() as session:
        sinistro = session.get(Sinistro, sinistro_id)
        if not sinistro:
            raise ValueError("Sinistro não encontrado.")
        if sinistro.status == "fechado":
            raise ValueError("Sinistro já está fechado.")

        sinistro.status = "fechado"
        sinistro.data_fechamento = date.today()

    log_event(
        acao="fechar",
        entidade="sinistro",
        payload={"sinistro_id": sinistro_id, "status": "fechado"},
        usuario="system",
    )
