
import joblib
import pandas as pd
from pathlib import Path

from scanner.url_feature_extractor import extract_features


# Load the trained Random Forest model
MODEL_PATH = Path(__file__).parent / "models" / "random_forest_url_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_url(url):
    # Extract URL features
    features = extract_features(url)

    # Convert features into a DataFrame
    data = pd.DataFrame([features])

    # Get prediction and probability
    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0][1]

    return {
        "prediction": "Phishing" if prediction == 1 else "Legitimate",
        "phishing_probability": round(float(probability) * 100, 2)
    }
