from datetime import datetime
from typing import Optional  # <--- Faltava esse!
from pydantic import BaseModel, Field

class CarBase(BaseModel):
    placa: str
    cor: str
    modelo: str

class CarCreate(CarBase):
    pass

class CarResponse(CarBase):
    id: int
    status: str

    class Config:
        from_attributes = True


class ParkingResponse(BaseModel):
    id: int
    placa: str
    entrada: datetime
    saida: Optional[datetime]
    valor_pago: float
    status: str

    class Config:
        from_attributes = True


