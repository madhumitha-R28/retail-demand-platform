import pandas as pd

from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.data_transformation import DataTransformation
from src.components.model_pipeline import ModelPipeline

raw_data_path = DataIngestion().initiate_data_ingestion()

df = pd.read_csv(raw_data_path)

DataValidation().validate(df)

train_df, test_df = DataTransformation().initiate_data_transformation(df)

ModelPipeline().train(train_df, test_df)

print("Training Completed Successfully")