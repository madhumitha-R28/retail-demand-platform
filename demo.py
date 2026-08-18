import pandas as pd

from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.data_transformation import DataTransformation

raw_data_path = DataIngestion().initiate_data_ingestion()

df = pd.read_csv(raw_data_path)

DataValidation().validate(df)

train_df, test_df = DataTransformation().initiate_data_transformation(df)

print(train_df.shape)
print(test_df.shape)
