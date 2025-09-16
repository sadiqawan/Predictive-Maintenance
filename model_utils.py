# model_utils.py
import joblib

model = joblib.load("maintenance_model.pkl")
scaler = joblib.load("scaler.pkl")

def predict_failure(features):
    """
    features = [temperature, vibration, pressure]
    returns: 0 (no failure) or 1 (failure)
    """
    scaled = scaler.transform([features])
    return int(model.predict(scaled)[0])
