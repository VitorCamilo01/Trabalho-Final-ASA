from sqlalchemy import Column, Integer, String, DateTime, Numeric
from datetime import datetime
from .database import Base


class Car(Base):
    __tablename__ = 'carros'

    id = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(String(10), nullable=False)
    cor = Column(String(20))
    modelo = Column(String(50))
    #entrada = Column(DateTime, default=datetime.now)
    #saida = Column(DateTime, nullable=True)
    #valor_pago = Column(Numeric(10, 2), default=0.0)
    status = Column(String(20), default='ATIVO')
