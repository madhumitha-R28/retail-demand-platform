import os
import sys
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error

from xgboost import XGBRegressor

from src.config.config import TrainingConfig
from src.exception.exception import CustomException


class ModelPipeline:

    def __init__(self):
        self.config = TrainingConfig()

    def train(self, train_df, test_df):

        try:

            train_df = train_df.sample(
                    n=100000,
                    random_state=42).copy()
            test_df = test_df.sample(
                     n=20000,
                    random_state=42).copy()
                    



            train_df["year"] = train_df["date"].dt.year
            train_df["day"] = train_df["date"].dt.day

            test_df["year"] = test_df["date"].dt.year
            test_df["day"] = test_df["date"].dt.day

            features = [
                "store_id",
                "item_id",
                "price",
                "promo",
                "weekday",
                "month",
                "year",
                "day"
            ]

            categorical = [
                "store_id",
                "item_id"
            ]

            numerical = [
                "price",
                "promo",
                "weekday",
                "month",
                "year",
                "day"
            ]

            preprocessor = ColumnTransformer(

                transformers=[

                    (

                        "cat",

                        Pipeline(

                            [

                                ("imputer", SimpleImputer(strategy="most_frequent")),

                                ("encoder", OrdinalEncoder())

                            ]

                        ),

                        categorical

                    ),

                    (

                        "num",

                        Pipeline(

                            [

                                ("imputer", SimpleImputer(strategy="median"))

                            ]

                        ),

                        numerical

                    )

                ]

            )

            model = Pipeline(

                [

                    ("preprocessor", preprocessor),

                    ("model", XGBRegressor(

                        random_state=42,

                        n_estimators=200,

                        learning_rate=0.05

                    ))

                ]

            )

            X_train = train_df[features]
            y_train = train_df["sales"]

            X_test = test_df[features]
            y_test = test_df["sales"]

            model.fit(X_train, y_train)

            pred = model.predict(X_test)

            mae = mean_absolute_error(y_test, pred)

            from src.logger.logging import logger

            logger.info(f"MAE: {mae}")
            print(f"MAE: {mae}")

            os.makedirs(self.config.artifacts_dir, exist_ok=True)

            joblib.dump(
                model,
             self.config.model_path
               ) 

            return model

        except Exception as e:

            raise CustomException(e, sys)