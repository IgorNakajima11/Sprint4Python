from sqlalchemy import Date, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.mysql import Base


class Sinistro(Base):
    __tablename__ = "sinistros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    apolice_id: Mapped[int] = mapped_column(ForeignKey("apolices.id"), nullable=False)
    data_abertura: Mapped[str] = mapped_column(Date, nullable=False)
    data_fechamento: Mapped[str] = mapped_column(Date, nullable=True)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    valor_estimado: Mapped[float] = mapped_column(Numeric(10, 2), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="aberto")  # aberto/fechado

    apolice = relationship("Apolice", back_populates="sinistros")
