
import cv2
import numpy as np
import re
from urllib.parse import urlparse, parse_qs

from scanner.hybrid_url_detector import analyze_url


# Extract URLs from QR content
def extract_urls(text):
    pattern = r'https?://[^\s<>"\']+|www\.[^\s<>"\']+'
    urls = re.findall(pattern, text, re.IGNORECASE)

    return list(dict.fromkeys(
        url.rstrip(".,;:)") for url in urls
    ))


# Detect QR content type
def detect_qr_type(text):
    lower = text.lower()

    if lower.startswith("upi://pay"):
        return "UPI Payment"
    if lower.startswith(("http://", "https://", "www.")):
        return "Website URL"
    if lower.startswith("wifi:"):
        return "Wi-Fi Credentials"
    if lower.startswith("mailto:"):
        return "Email"
    if lower.startswith("tel:"):
        return "Phone Number"
    if "begin:vcard" in lower:
        return "Contact Card"
    if lower.startswith("sms:"):
        return "SMS"
    if lower.startswith("upi://"):
        return "UPI"

    return "Plain Text"


# Extract UPI payment details
def extract_payment_details(text):
    if not text.lower().startswith("upi://"):
        return {}

    parsed = urlparse(text)
    params = parse_qs(parsed.query)

    upi_id = params.get("pa", [None])[0]

    return {
        "receiver_name": params.get("pn", ["Not available"])[0],
        "receiver_upi_id": upi_id or "Not available",
        "currency": params.get("cu", ["Not specified"])[0]
    }


# Classify payment QR
def classify_payment(text, payment_details):
    if not payment_details:
        return "Not Applicable", []

    warnings = []
    lower = text.lower()

    upi_id = payment_details["receiver_upi_id"]

    suspicious_phrases = [
        "pay to claim",
        "pay to receive prize",
        "send money to unlock",
        "pay processing fee to claim",
        "refund fee",
        "verification payment",
        "account blocked pay",
        "pay to get free gift"
    ]

    if any(phrase in lower for phrase in suspicious_phrases):
        warnings.append(
            "Suspicious payment-related instructions detected."
        )
        return "Suspicious Payment", warnings

    if upi_id == "Not available" or not re.fullmatch(
        r"[^@\s]+@[^@\s]+", upi_id
    ):
        warnings.append(
            "The QR code does not contain a valid-looking UPI payment address."
        )
        return "Payment Requires Review", warnings

    return "Normal Payment QR", warnings


# Detect suspicious content
def detect_suspicious_content(text, urls):
    warnings = []

    shortened_domains = [
        "bit.ly", "tinyurl.com", "t.co", "is.gd",
        "cutt.ly", "rb.gy", "shorturl.at"
    ]

    for url in urls:
        parsed = urlparse(
            url if url.startswith(("http://", "https://"))
            else "https://" + url
        )

        domain = (parsed.hostname or "").lower()

        if any(
            domain == item or domain.endswith("." + item)
            for item in shortened_domains
        ):
            warnings.append(
                "Shortened URL detected. Its final destination is hidden."
            )

    lower = text.lower()

    suspicious_words = [
        "password", "verify-account",
        "claim-prize", "free-gift", "login-now"
    ]

    if any(word in lower for word in suspicious_words):
        warnings.append(
            "Potentially misleading or suspicious wording detected."
        )

    return warnings


# Analyze extracted URLs
def analyze_detected_urls(urls):
    results = []

    for url in urls:
        scan_url = (
            url if url.startswith(("http://", "https://"))
            else "https://" + url
        )

        try:
            result = analyze_url(scan_url)

            if not isinstance(result, dict):
                result = {"analysis": str(result)}

            results.append({
                "url": url,
                "analysis": result
            })

        except Exception:
            results.append({
                "url": url,
                "analysis": {
                    "error": "Unable to analyze this URL."
                }
            })

    return results


# Determine overall QR risk
def determine_risk(url_results, warnings, payment_status):
    risk_level = "No obvious indicators detected"

    if payment_status == "Suspicious Payment":
        risk_level = "Suspicious"

    elif payment_status == "Payment Requires Review":
        risk_level = "Requires Review"

    if warnings and risk_level == "No obvious indicators detected":
        risk_level = "Requires Review"

    for item in url_results:
        analysis = item["analysis"]

        if not isinstance(analysis, dict):
            continue

        final_result = str(
            analysis.get("final_result", "")
        ).lower()

        if any(word in final_result for word in [
            "dangerous", "malicious", "phishing", "high risk"
        ]):
            return "High Risk"

        if any(word in final_result for word in [
            "suspicious", "warning", "medium risk"
        ]):
            risk_level = "Suspicious"

        elif final_result and any(word in final_result for word in [
            "safe", "legitimate", "low risk"
        ]):
            continue

        elif final_result:
            if risk_level == "No obvious indicators detected":
                risk_level = "Requires Review"

    return risk_level


# Main QR analyzer
def analyze_qr(uploaded_file):
    image_bytes = uploaded_file.read()

    if not image_bytes:
        raise ValueError("Please upload an image.")

    image_array = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Invalid image file.")

    detector = cv2.QRCodeDetector()
    decoded_text, points, _ = detector.detectAndDecode(image)

    if points is None or not decoded_text:
        raise ValueError("No QR code found in the uploaded image.")

    qr_type = detect_qr_type(decoded_text)
    urls = extract_urls(decoded_text)

    payment_details = extract_payment_details(decoded_text)

    payment_status, payment_warnings = classify_payment(
        decoded_text, payment_details
    )

    url_results = analyze_detected_urls(urls)

    warnings = detect_suspicious_content(decoded_text, urls)
    warnings.extend(payment_warnings)

    risk_level = determine_risk(
        url_results, warnings, payment_status
    )

    return {
        "decoded_text": decoded_text,
        "qr_type": qr_type,
        "urls": urls,
        "url_analysis": url_results,
        "payment_details": payment_details,
        "payment_status": payment_status,
        "suspicious_content": warnings,
        "risk_level": risk_level,
        "message": "QR code detected and analyzed successfully."
    }
