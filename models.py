from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from datetime import datetime


class Cliente(Base):
    __tablename__ = "clientes"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(100), index=True)
    whatsapp : Mapped[str] = mapped_column()
    
    
class Servico(Base):
    __tablename__ = "servicos"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(100), index=True)
    preco : Mapped[float] = mapped_column(default=0.0, nullable=False)
    
    
class Agendamento(Base):
    __tablename__ = "agendamentos"
    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"))
    servico_id : Mapped[int] = mapped_column(ForeignKey("servicos.id"))
    data_hora: Mapped[datetime] = mapped_column()
    status : Mapped[str] = mapped_column(default="agendado")
    
    