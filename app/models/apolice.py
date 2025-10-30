from sqlalchemy import Date, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mysql import Base


class Apolice(Base):
    __tablename__ = "apolices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    numero: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"), nullable=False)
    seguro_id: Mapped[int] = mapped_column(ForeignKey("seguros.id"), nullable=False)

    vigencia_inicio: Mapped[str] = mapped_column(Date, nullable=False)
    vigencia_fim: Mapped[str] = mapped_column(Date, nullable=False)
    premio_total: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="emitida")

    cliente = relationship("Cliente", back_populates="apolices")
    seguro = relationship("Seguro", back_populates="apolices")
    sinistros = relationship("Sinistro", back_populates="apolice")
