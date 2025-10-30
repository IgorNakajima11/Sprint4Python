from dotenv import load_dotenv
import pytest

load_dotenv(".env.test", override=True)

from pymongo.collection import Collection

from app.db.mongo import get_logs_collection
from app.db.mysql import Base, SessionLocal, create_all_tables, engine


@pytest.fixture(scope="session", autouse=True)
def _prepare_mysql_db():
    """
    Cria todas as tabelas no início da sessão de testes e as derruba ao final.
    """
    create_all_tables()
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def mysql_session():
    """
    Fornece uma sessão isolada por teste (com rollback).
    """
    session = SessionLocal()
    trans = session.begin()
    try:
        yield session
    finally:
        trans.rollback()
        session.close()


@pytest.fixture(autouse=True)
def clean_mongo_logs():
    """
    Limpa a coleção de logs ANTES de cada teste.
    """
    col: Collection = get_logs_collection()
    col.delete_many({})
    yield
    col.delete_many({})


@pytest.fixture
def mongo_logs_collection():
    """
    Retorna a coleção de logs (útil para asserts).
    """
    return get_logs_collection()
