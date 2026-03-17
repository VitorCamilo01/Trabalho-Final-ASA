from fastapi import FastAPI
from typing import Optional
from routes.car import router as car_rotas
from models.database import engine, Base
from models.car import Car

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(car_rotas)

