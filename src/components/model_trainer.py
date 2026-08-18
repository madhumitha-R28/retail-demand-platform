import sys
import joblib

from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error

from src.exception.exception import CustomException
from src.logger.logging import logger
from src.config.config import TrainingConfig


class ModelTrainer:

    def __init__(self):
        self.config = TrainingConfig()

    def train(self, train_df, test_df):

        try:

            train_df = train_df.sample(
                      n=100000,
                      random_state=42
            ).copy()
            test_df = test_df.copy()

            # Feature Engineering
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

            X_train = train_df[features]
            y_train = train_df["sales"]

            X_test = test_df[features]
            y_test = test_df["sales"]

            # Encode categorical columns
            for col in ["store_id", "item_id"]:
                mapping = {
                    k: i
                    for i, k in enumerate(train_df[col].unique())
                }

                X_train[col] = X_train[col].map(mapping)
                X_test[col] = X_test[col].map(mapping).fillna(-1)

            model = XGBRegressor(
                n_estimators=100,
                learning_rate=0.1,
                random_state=42
            )

            model.fit(X_train, y_train)

            pred = model.predict(X_test)

            mae = mean_absolute_error(y_test, pred)

            logger.info(f"MAE : {mae}")

            joblib.dump(
                model,
                self.config.model_path
            )

            return model

        except Exception as e:
            raise CustomException(e, sys)