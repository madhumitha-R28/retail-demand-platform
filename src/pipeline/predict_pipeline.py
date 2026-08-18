import pandas as pd
import joblib

from src.config.config import TrainingConfig


class PredictionPipeline:

    def __init__(self):

        self.model = joblib.load(
            TrainingConfig().model_path
        )

    def predict(
        self,
        store_id,
        item_id,
        price,
        promo,
        weekday,
        month,
        year,
        day
    ):

        df = pd.DataFrame(
            {
                "store_id": [store_id],
                "item_id": [item_id],
                "price": [price],
                "promo": [promo],
                "weekday": [weekday],
                "month": [month],
                "year": [year],
                "day": [day]
            }
        )

        prediction = self.model.predict(df)

        return float(prediction[0])