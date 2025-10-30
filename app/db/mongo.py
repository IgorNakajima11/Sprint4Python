from pymongo import MongoClient

from app.config.settings import mongo_settings

_client = MongoClient(mongo_settings.uri)
_db = _client[mongo_settings.db]


def get_logs_collection():
    return _db[mongo_settings.logs_collection]
