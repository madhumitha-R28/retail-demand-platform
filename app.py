from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

from src.pipeline.predict_pipeline import PredictionPipeline

app = FastAPI(
    title="Retail Demand Forecast API",
    version="1.0"
)

pipeline = PredictionPipeline()


class PredictionRequest(BaseModel):

    store_id: str
    item_id: str
    price: float
    promo: int
    weekday: int
    month: int
    year: int
    day: int


@app.get("/")
def home():

    return {
        "message": "Retail Demand Forecast API is Running!"
    }

@app.get("/health")
def health():

    return {

        "status": "healthy",

        "model_loaded": True

    }




@app.post("/predict")
def predict(request: PredictionRequest):

    try:

        prediction = pipeline.predict(

            store_id=request.store_id,
            item_id=request.item_id,
            price=request.price,
            promo=request.promo,
            weekday=request.weekday,
            month=request.month,
            year=request.year,
            day=request.day

        )

        return {

            "status": "success",

            "prediction": {

                "predicted_sales": round(float(prediction), 2)

            },

            "model": "XGBoost",

            "api_version": "1.0"

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )