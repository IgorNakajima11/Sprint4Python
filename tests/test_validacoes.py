from datetime import date

import pytest

from app.services.apolices import emitir_apolice
from app.services.sinistros import abrir_sinistro


def test_nao_emite_apolice_cliente_inexistente():
    with pytest.raises(ValueError):
        emitir_apolice(
            cliente_id=9999,
            seguro_id=1,
            premio_total=1000.0,
            vigencia_inicio=date(2025, 1, 1),
            vigencia_fim=date(2025, 12, 31),
        )


def test_nao_abre_sinistro_em_apolice_inexistente():
    with pytest.raises(ValueError):
        abrir_sinistro(apolice_id=9999, descricao="Teste", valor_estimado=1000.0)
