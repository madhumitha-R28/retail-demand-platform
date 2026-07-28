from src.exception.exception import CustomException
from src.logger.logging import logger
import pandas as pd
import sys


class DataValidation:

    REQUIRED_COLUMNS = [
        "date",
        "store_id",
        "item_id",
        "sales",
        "price",
        "promo",
        "weekday",
        "month"
    ]

    def validate(self, df: pd.DataFrame):

        try:

            missing = [
                col for col in self.REQUIRED_COLUMNS
                if col not in df.columns
            ]

            if missing:
                raise Exception(f"Missing Columns: {missing}")

            logger.info("Validation Successful")

            return True

        except Exception as e:
            raise CustomException(e, sys)