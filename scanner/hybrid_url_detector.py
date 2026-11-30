from scanner.ml_url_predictor import predict_url
from scanner.manual_url_rules import check_url_rules


def analyze_url(url):
    # Get ML prediction
    ml_result = predict_url(url)

    # Get manual rule results
    rule_result = check_url_rules(url)

    ml_prediction = ml_result["prediction"]
    probability = ml_result["phishing_probability"]
    risk_score = rule_result["risk_score"]
    warnings = rule_result["warnings"]

    # Combine both results
    if risk_score >= 50 or (
        ml_prediction == "Phishing" and risk_score >= 25
    ):
        final_result = "High Risk"
    elif ml_prediction == "Phishing" or risk_score >= 25:
        final_result = "Suspicious"
    else:
        final_result = "Legitimate"

    return {
        "final_result": final_result,
        "ml_prediction": ml_prediction,
        "phishing_probability": probability,
        "manual_risk_score": risk_score,
        "warnings": warnings
    }