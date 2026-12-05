# Retail Demand Forecast Platform

An end-to-end machine learning project that predicts retail product demand using historical sales data. It uses an XGBoost regression model and exposes predictions through a REST API built with FastAPI.

## 1. Project Overview

Retail businesses need to estimate product demand to make better inventory and sales decisions.

This project uses historical store-level sales data and product-related features to predict the expected sales quantity for a given store and item.

The project covers the main machine learning workflow, from data ingestion and preprocessing to model training, evaluation, and API-based prediction.

## 2. Key Features

- Loads historical retail sales data.
- Validates the input dataset.
- Handles missing values.
- Splits data into training and testing sets.
- Performs categorical encoding and numerical preprocessing.
- Trains an XGBoost regression model.
- Evaluates the model using Mean Absolute Error (MAE).
- Saves the trained machine learning pipeline.
- Supports standalone predictions.
- Exposes predictions through a FastAPI REST API.

## 3. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Backend API | FastAPI |
| API Validation | Pydantic |
| Model Serialization | Joblib |
| API Server | Uvicorn |
| Version Control | Git, GitHub |

## 4. Machine Learning Workflow

1. **Data Ingestion:** Loads the retail sales dataset from the local data directory.
2. **Data Validation:** Checks the dataset before processing.
3. **Data Transformation:** Converts date values, removes missing records, and splits the dataset into training and testing sets.
4. **Feature Engineering:** Extracts year and day from the date column.
5. **Preprocessing:** Applies ordinal encoding to categorical features and median imputation to numerical features.
6. **Model Training:** Trains an XGBoost regression model.
7. **Model Evaluation:** Calculates Mean Absolute Error on the test dataset.
8. **Model Saving:** Saves the complete preprocessing and prediction pipeline using Joblib.
9. **Prediction:** Loads the saved model to generate predictions.
10. **API Integration:** Makes predictions available through FastAPI.

## 5. Model Details

**Algorithm:** XGBoost Regressor

**Target variable:** `sales`

**Input features:**
- `store_id`
- `item_id`
- `price`
- `promo`
- `weekday`
- `month`
- `year`
- `day`

**Model configuration:**
- Number of estimators: 200
- Learning rate: 0.05
- Random state: 42

The preprocessing steps and trained model are stored together in a Scikit-learn pipeline.

The model evaluation process calculates Mean Absolute Error (MAE) using the test dataset.

## 6. Project Structure

```text
retail-demand-platform/
│
├── artifacts/
│   └── forecast_pipeline.pkl
│
├── data/
│   └── raw/
│       └── store_sales.csv
│
├── src/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_validation.py
│   │   ├── data_transformation.py
│   │   └── model_pipeline.py
│   │
│   ├── config/
│   │   └── config.py
│   │
│   ├── pipeline/
│   │   └── predict_pipeline.py
│   │
│   ├── exception/
│   └── logger/
│
├── app.py
├── train.py
├── predict.py
├── requirements.txt
└── README.md
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/madhumitha-R28/retail-demand-platform.git

cd retail-demand-platform
```

### Step 2: Create a virtual environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

## 8. Running the Project

### A. Run a standalone prediction

The trained model is included in the repository.

```bash
python predict.py
```

Example output:

```text
Predicted Sales: 62.896
```

### B. Start the FastAPI server

```bash
uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### C. Test the API

Open the interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Use the `POST /predict` endpoint with the following sample input:

```json
{
  "store_id": "store_1",
  "item_id": "item_1",
  "price": 150.5,
  "promo": 1,
  "weekday": 2,
  "month": 8,
  "year": 2026,
  "day": 6
}
```

Example prediction:

```json
{
  "status": "success",
  "prediction": {
    "predicted_sales": 61.64
  },
  "model": "XGBoost",
  "api_version": "1.0"
}
```

The sample store and item IDs must be categories known to the trained model.

## 9. Retraining the Model

The trained model is already included in the repository, so retraining is not required to use the prediction functionality.

To train the model again:

1. Obtain the original retail sales dataset.
2. Place it at:

```text
data/raw/store_sales.csv
```

3. Run:

```bash
python train.py
```

The training pipeline loads and processes the dataset, trains the XGBoost model, evaluates it, and saves the trained pipeline to:

```text
artifacts/forecast_pipeline.pkl
```

**Note:** The original dataset is not included in this repository because of its large file size. It is required only when retraining the model.

## 10. Future Improvements

- Add a frontend dashboard for visualizing demand predictions.
- Integrate inventory-related analytics.
- Improve model evaluation and monitoring.

---

**Author:** Madhumitha R  
**GitHub:** https://github.com/madhumitha-R28