from fastapi import APIRouter, Response, status, Depends, HTTPException
from schemas.car import CarCreate, CarResponse, ParkingResponse
from models.car import Car as CarModel
from models.parking import Parking
from models.database import *
from sqlalchemy.orm import Session
from mensageria.publisher import publish_veiculo_entrou, publish_veiculo_saiu

router = APIRouter()

@router.get("/car", response_model=list[CarResponse])
def get(db: Session = Depends(get_db)):
    cars = db.query(CarModel).all()
    return cars

@router.post("/car", response_model=CarResponse, status_code=status.HTTP_201_CREATED)
def criar_carro(car: CarCreate, db: Session = Depends(get_db)):
    # 1. Busca no banco para ver se a placa já existe
    carro_existente = db.query(CarModel).filter(CarModel.placa == car.placa).first()

    if carro_existente:
        # Se o carro já existe, NÃO criamos um novo. 
        # Apenas atualizamos os dados e garantimos que o status é ATIVO
        carro_existente.modelo = car.modelo
        carro_existente.cor = car.cor
        carro_existente.status = "ATIVO"
        
        db.commit()
        db.refresh(carro_existente)
        
        # Envia para a fila (O Subscriber vai ver que já tá ativo e só ignorar)
        publish_veiculo_entrou(carro_existente)
        
        return carro_existente
    else:
        # 2. Se a placa não existir, aí sim criamos um do zero
        new_car = CarModel(**car.model_dump())
        new_car.status = "ATIVO" # Garante que nasce ativo
        
        db.add(new_car)
        db.commit()
        db.refresh(new_car)
        
        # Envia para a fila (O Subscriber vai registrar a entrada no pátio)
        publish_veiculo_entrou(new_car)
        
        return new_car
    
@router.put("/car/{placa}/saida", response_model=ParkingResponse)
def registrar_saida(placa: str, db: Session = Depends(get_db)):
    # 1. Buscar o carro na tabela carros usando a PLACA (e convertendo para maiúsculo por segurança)
    placa_upper = placa.upper()
    car = db.query(CarModel).filter(CarModel.placa == placa_upper).first()
    
    if not car:
        raise HTTPException(status_code=404, detail="Carro não encontrado no sistema")
    
    # 2. Buscar o registro de estacionamento ATIVO para esta placa
    parking = db.query(Parking).filter(
        Parking.placa == placa_upper,
        Parking.status == "ATIVO"
    ).first()
    
    if not parking:
        raise HTTPException(status_code=404, detail="O carro não possui entrada ATIVA no estacionamento")
    
    # 3. Registrar saída (Calcula o valor pago e muda o status do Parking para FINALIZADO)
    parking.registrar_saida()
    
    # 4. Atualizar o status do carro na tabela principal para INATIVO
    car.status = "INATIVO"
    
    db.commit()
    db.refresh(parking)
    
    # 5. Publicar o evento de saída na fila do RabbitMQ
    publish_veiculo_saiu(parking)
    
    return parking

@router.put("/car/{car_id}", response_model=CarResponse)
def atualizar_carro(car_id: int, dados: CarCreate, db: Session = Depends(get_db)):
    car = db.query(CarModel).filter(CarModel.id == car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    car.placa = dados.placa
    car.cor = dados.cor
    car.modelo = dados.modelo

    db.commit()
    db.refresh(car)

    return car

@router.delete("/car/{car_id}", status_code=204)
def deletar_carro(car_id: int, db: Session = Depends(get_db)):
    car = db.query(CarModel).filter(CarModel.id == car_id).first()

    if not car:
        raise HTTPException(status_code=404, detail="Carro não encontrado")

    db.delete(car)
    db.commit()

    return



