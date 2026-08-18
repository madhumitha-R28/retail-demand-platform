from src.pipeline.predict_pipeline import PredictionPipeline

pipeline = PredictionPipeline()

prediction = pipeline.predict(
    store_id="store_1",
    item_id="item_1",
    price=29.99,
    promo=1,
    weekday=2,
    month=8,
    year=2026,
    day=4
)

print(f"Predicted Sales: {prediction}")