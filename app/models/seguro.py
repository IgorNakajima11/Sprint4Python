from sqlalchemy import Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mysql import Base


class Seguro(Base):
    __tablename__ = "seguros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    cobertura: Mapped[str] = mapped_column(String(255), nullable=False)
    premio_base: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)

    apolices = relationship("Apolice", back_populates="seguro")
