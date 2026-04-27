from fastapi import APIRouter, Request
from api.components.load_model import LoadModel
import numpy as np
from pydantic import BaseModel

class HousePredictBody(BaseModel):
    area_m2: float
    bedrooms: int
    house_age_years: float

house_router = APIRouter(
    prefix="/house",
    tags=["house"],
)

@house_router.get("/")
def health_check():
    return { "status": "ok" }

def predict_house_price(body: HousePredictBody, request: Request):
    model: LoadModel = request.app.state.model
    X = np.array([[body.area_m2, body.bedrooms, body.house_age_years]])
    return { "prediction": float(model.predict(X)) }

@house_router.post("/predict")
async def predict(body: HousePredictBody, request: Request):
    return predict_house_price(body, request)