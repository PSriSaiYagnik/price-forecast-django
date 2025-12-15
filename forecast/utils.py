import joblib
import os

# Get base directory (where manage.py is)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "price_forecast_model.pkl")

# Load model once
model = joblib.load(MODEL_PATH)

def get_prediction():
    """
    Returns next 12 predictions
    """
    forecast = model.forecast(steps=12)
    return forecast.tolist()
