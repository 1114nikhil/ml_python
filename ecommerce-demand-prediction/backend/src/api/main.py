from fastapi import FastAPI
from pydantic import BaseModel
from models.predict import predict
from src.config.settings import MODEL_PATH

from fastapi.middleware.cors import CORSMiddleware



app= FastAPI(title="E-commerce Demand Prediction API", version="1.0")

#CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class DemandRequest(BaseModel):
    price: float
    discount: float
    day_of_week: int
    is_weekend: int

@app.post("/")
def home():
    return{"message":"API Running"}

@app.post("/predict")
def predict_sales(request: DemandRequest):
    result = predict(request.dict(),MODEL_PATH)
    return {"predicted_sales": result}