from app.services.logger import log_event


def test_log_event_insere_documento(mongo_logs_collection):
    log_event("teste", "debug", {"hello": "world"}, usuario="pytest")
    doc = mongo_logs_collection.find_one({"acao": "teste"})
    assert doc is not None
    assert doc["usuario"] == "pytest"
    assert doc["entidade"] == "debug"
    assert doc["payload"]["hello"] == "world"
