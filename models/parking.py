from sqlalchemy import Column, Integer, String, DateTime, Numeric
from datetime import datetime
from .database import Base


class Parking(Base):
    __tablename__ = 'estacionamento'

    id = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(String(10), nullable=False)
    entrada = Column(DateTime, default=datetime.now)
    saida = Column(DateTime, nullable=True)
    valor_pago = Column(Numeric(10, 2), default=0.0)
    status = Column(String(20), default='ATIVO')
    
    
    def registrar_saida(self, valor_hora=10.0):
        self.saida = datetime.now()

        duracao = self.saida - self.entrada
        horas = duracao.total_seconds() / 3600

        if horas < 1:
            horas = 1

        self.valor_pago = round(horas * valor_hora, 2)
        self.status = "FINALIZADO"