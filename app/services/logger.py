from datetime import datetime

from app.db.mongo import get_logs_collection


def log_event(acao: str, entidade: str, payload: dict, usuario: str = "system") -> None:
    col = get_logs_collection()
    col.insert_one(
        {
            "ts": datetime.utcnow(),
            "usuario": usuario,
            "acao": acao,
            "entidade": entidade,
            "payload": payload,
        }
    )
