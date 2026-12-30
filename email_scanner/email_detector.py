
from scanner.hybrid_url_detector import analyze_url


def analyze_email(parsed_email):
    headers = parsed_email["headers"]
    body = parsed_email["body"]
    urls = parsed_email["urls"]

    warnings = []
    risk_score = 0
    url_results = []

    sender = headers.get("from", "").lower()
    reply_to = headers.get("reply_to", "").lower()

    # Check sender and Reply-To mismatch
    if reply_to and sender and reply_to != sender:
        warnings.append("Sender and Reply-To addresses do not match.")
        risk_score += 25

    # Check suspicious email language
    suspicious_words = [
        "urgent", "immediately", "verify your account",
        "suspended", "password", "click here",
        "account blocked", "confirm your identity"
    ]

    body_lower = body.lower()

    for word in suspicious_words:
        if word in body_lower:
            warnings.append(
                f"Suspicious email language detected: {word}"
            )
            risk_score += 10

    # Check missing sender
    if not sender:
        warnings.append("Sender information is missing.")
        risk_score += 15

    # Analyze every extracted URL
    for url in urls:
        result = analyze_url(url)

        url_results.append({
            "url": url,
            "analysis": result
        })

        if result["final_result"] == "High Risk":
            warnings.append(f"High-risk URL detected: {url}")
            risk_score += 30
        elif result["final_result"] == "Suspicious":
            warnings.append(f"Suspicious URL detected: {url}")
            risk_score += 15

    if len(urls) > 3:
        warnings.append("Email contains multiple URLs.")
        risk_score += 10

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        final_result = "High Risk"
    elif risk_score >= 20:
        final_result = "Suspicious"
    else:
        final_result = "Low Risk"

    return {
        "headers": headers,
        "sender": headers.get("from", ""),
        "to": headers.get("to", ""),
        "cc": headers.get("cc", ""),
        "reply_to": headers.get("reply_to", ""),
        "subject": headers.get("subject", ""),
        "date": headers.get("date", ""),
        "result": final_result,
        "risk_score": risk_score,
        "warnings": warnings,
        "url_count": len(urls),
        "url_results": url_results,
        "attachment_count": len(parsed_email["attachments"])
    }
