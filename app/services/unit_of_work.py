from contextlib import contextmanager

from sqlalchemy.orm import Session

from app.db.mysql import SessionLocal


@contextmanager
def uow() -> Session:
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
