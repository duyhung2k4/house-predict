from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from api.components.load_model import LoadModel
from contextlib import asynccontextmanager
from api.routes.house import HousePredictBody, house_router, predict_house_price
from api.routes.ui import ui_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = LoadModel()
    yield

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(house_router)
app.include_router(ui_router)

@app.post("/predict")
async def predict(body: HousePredictBody, request: Request):
    return predict_house_price(body, request)