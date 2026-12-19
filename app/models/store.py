from sqlalchemy import Column, Integer, String
from app.database import Base

class LojaModel(Base):
    __tablename__ = "lojas"

    id = Column(Integer, primary_key=True, index=True)
    nome_fantasia = Column(String(100), index=True, nullable=False)
    endereco = Column(String(200), nullable=False)
    whatsapp = Column(String(20), nullable=False)
    categoria = Column(String(50), nullable=True)