from datetime import date

from app.models.apolice import Apolice
from app.models.sinistro import Sinistro
from app.services.apolices import cancelar_apolice, emitir_apolice
from app.services.clientes import criar_cliente
from app.services.seguros import criar_seguro
from app.services.sinistros import abrir_sinistro, fechar_sinistro


def test_fluxo_completo_apolice_sinistro(mysql_session, mongo_logs_collection):

    cliente_id = criar_cliente("Cliente Teste", "11122233344", "cli@teste.com")
    seguro_id = criar_seguro("Auto", "Roubo, Colisão", 1000.00)

    apolice_id = emitir_apolice(
        cliente_id=cliente_id,
        seguro_id=seguro_id,
        premio_total=2500.00,
        vigencia_inicio=date(2025, 1, 1),
        vigencia_fim=date(2025, 12, 31),
    )

    sinistro_id = abrir_sinistro(
        apolice_id=apolice_id,
        descricao="Batida traseira",
        valor_estimado=5000.00,
    )

    fechar_sinistro(sinistro_id)

    # 5) cancela apólice
    cancelar_apolice(apolice_id)

    ap = mysql_session.get(Apolice, apolice_id)
    assert ap is not None
    assert ap.status == "cancelada"

    sin = mysql_session.get(Sinistro, sinistro_id)
    assert sin is not None
    assert sin.status == "fechado"
    assert sin.data_fechamento is not None

    logs = list(mongo_logs_collection.find({}))
    actions = [l["acao"] for l in logs]
    for expected in ["criar", "criar", "emitir", "cancelar", "abrir", "fechar"]:
        assert expected in actions
