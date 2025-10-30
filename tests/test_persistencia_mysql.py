from app.models.cliente import Cliente
from app.services.clientes import criar_cliente


def test_criar_cliente_persiste(mysql_session):
    novo_id = criar_cliente("Maria", "00011122233", "maria@ex.com")
    c = mysql_session.get(Cliente, novo_id)
    assert c is not None
    assert c.nome == "Maria"
