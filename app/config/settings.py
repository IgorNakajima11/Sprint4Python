from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass
class MySQLSettings:
    host: str = os.getenv("MYSQL_HOST", "localhost")
    port: int = int(os.getenv("MYSQL_PORT", "3306"))
    user: str = os.getenv("MYSQL_USER", "root")
    password: str = os.getenv("MYSQL_PASSWORD", "")
    db: str = os.getenv("MYSQL_DB", "seguradora_sprint4")

    @property
    def url(self) -> str:
        # Ex.: mysql+pymysql://root:senha@localhost:3306/seguradora_sprint4
        return f"mysql+pymysql://{self.user}:{self.password}@{self.host}:{self.port}/{self.db}"


@dataclass
class MongoSettings:
    uri: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    db: str = os.getenv("MONGO_DB", "seguradora_sprint4")
    logs_collection: str = os.getenv("MONGO_LOGS_COLLECTION", "logs")


@dataclass
class AppSettings:
    env: str = os.getenv("APP_ENV", "dev")


mysql_settings = MySQLSettings()
mongo_settings = MongoSettings()
app_settings = AppSettings()
