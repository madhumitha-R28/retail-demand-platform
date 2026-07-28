import os
import pandas as pd

from src.config.config import TrainingConfig
from src.logger.logging import logger
from src.exception.exception import CustomException
import sys


class DataIngestion:

    def __init__(self):
        self.config = TrainingConfig()

    def initiate_data_ingestion(self):

        logger.info("Data Ingestion Started")

        try:

            df = pd.read_csv("data/raw/store_sales.csv")

            logger.info("Dataset Loaded Successfully")

            os.makedirs(self.config.artifacts_dir, exist_ok=True)

            df.to_csv(
                self.config.raw_data_path,
                index=False
            )

            logger.info("Raw Dataset Saved Successfully")

            return self.config.raw_data_path

        except Exception as e:
            raise CustomException(e, sys)