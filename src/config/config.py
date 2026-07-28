import os
from dataclasses import dataclass


@dataclass
class TrainingConfig:
    artifacts_dir: str = os.path.join(os.getcwd(), "artifacts")

    raw_data_path: str = os.path.join(
        artifacts_dir,
        "raw.csv"
    )

    train_data_path: str = os.path.join(
        artifacts_dir,
        "train.csv"
    )

    test_data_path: str = os.path.join(
        artifacts_dir,
        "test.csv"
    )

    model_path: str = os.path.join(
        artifacts_dir,
        "model.pkl"
    )