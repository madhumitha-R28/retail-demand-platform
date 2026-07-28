import sys
import pandas as pd

from sklearn.model_selection import train_test_split

from src.exception.exception import CustomException
from src.logger.logging import logger
from src.config.config import TrainingConfig


class DataTransformation:

    def __init__(self):
        self.config = TrainingConfig()

    def initiate_data_transformation(self, df):

        try:

            logger.info("Starting Data Transformation")

            # Date conversion
            df["date"] = pd.to_datetime(df["date"])

            # Missing values
            df = df.dropna()

            # Train-Test Split
            train_df, test_df = train_test_split(
                df,
                test_size=0.2,
                random_state=42
            )

            train_df.to_csv(
                self.config.train_data_path,
                index=False
            )

            test_df.to_csv(
                self.config.test_data_path,
                index=False
            )

            logger.info("Data Transformation Completed")

            return train_df, test_df

        except Exception as e:
            raise CustomException(e, sys)