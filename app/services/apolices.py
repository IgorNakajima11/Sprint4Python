from datetime import date

from app.models.apolice import Apolice
from app.models.cliente import Cliente
from app.models.seguro import Seguro
from app.services.logger import log_event
from app.services.unit_of_work import uow


def emitir_apolice(
    cliente_id: int, seguro_id: int, premio_total: float, vigencia_inicio: date, vigencia_fim: date
) -> int:
    with uow() as session:
        cliente = session.get(Cliente, cliente_id)
        seguro = session.get(Seguro, seguro_id)
        if not cliente or not seguro:
            raise ValueError("Cliente ou Seguro não encontrado.")

        numero = f"AP-{cliente_id}-{seguro_id}-{int(date.today().strftime('%Y%m%d'))}"
        apolice = Apolice(
            numero=numero,
            cliente_id=cliente_id,
            seguro_id=seguro_id,
            premio_total=premio_total,
            vigencia_inicio=vigencia_inicio,
            vigencia_fim=vigencia_fim,
            status="emitida",
        )
        session.add(apolice)
        session.flush()

        apolice_id = apolice.id

    log_event(
        acao="emitir",
        entidade="apolice",
        payload={
            "apolice_id": apolice_id,
            "cliente_id": cliente_id,
            "seguro_id": seguro_id,
            "premio_total": float(premio_total),
            "vigencia_inicio": str(vigencia_inicio),
            "vigencia_fim": str(vigencia_fim),
        },
        usuario="system",
    )

    return apolice_id


def cancelar_apolice(apolice_id: int):
    with uow() as session:
        apolice = session.get(Apolice, apolice_id)
        if not apolice:
            raise ValueError("Apólice não encontrada.")
        if apolice.status == "cancelada":
            raise ValueError("Apólice já está cancelada.")

        apolice.status = "cancelada"

    log_event(
        acao="cancelar",
        entidade="apolice",
        payload={"apolice_id": apolice_id, "status": "cancelada"},
        usuario="system",
    )
