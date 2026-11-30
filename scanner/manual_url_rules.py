
import re
import ipaddress
from urllib.parse import urlparse, unquote
import tldextract
from rapidfuzz.fuzz import ratio

# Use the same offline Public Suffix List approach
extract_domain = tldextract.TLDExtract(suffix_list_urls=())


# Common brands frequently impersonated in phishing URLs
BRANDS = [
    "google",
    "paypal",
    "amazon",
    "microsoft",
    "apple",
    "facebook",
    "instagram",
    "netflix",
    "linkedin",
    "whatsapp",
    "instagram",
    "sbi",
    "hdfc",
    "icici",
]


def check_url_rules(url):
    url = str(url).strip()

    if not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', url):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname or ""
    except ValueError:
        return {
            "risk_score": 100,
            "warnings": ["Malformed URL structure"],
        }

    warnings = []
    risk_score = 0

    # Rule 1: Check whether hostname is an IP address
    try:
        ipaddress.ip_address(hostname)
        warnings.append("URL uses an IP address instead of a domain")
        risk_score += 25
    except ValueError:
        pass

    # Rule 2: Check suspicious URL keywords
    suspicious_words = [
        "login", "verify", "update", "secure",
        "account", "password", "banking",
        "signin", "confirm", "wallet"
    ]

    lower_url = url.lower()

    found_words = [
        word for word in suspicious_words
        if word in lower_url
    ]

    if found_words:
        warnings.append(
            "Contains suspicious keywords: " + ", ".join(found_words)
        )
        risk_score += min(len(found_words) * 5, 20)

    # Rule 3: Check for suspicious subdomain structure
    extracted = extract_domain(hostname)

    if extracted.subdomain:
        subdomains = extracted.subdomain.split(".")

        if len(subdomains) >= 3:
            warnings.append("Contains an unusually large number of subdomains")
            risk_score += 15

        if any(
            word in extracted.subdomain.lower()
            for word in ["login", "secure", "verify", "account"]
        ):
            warnings.append("Sensitive keywords appear in subdomains")
            risk_score += 15

    
    
        # Rule 4: Check possible brand impersonation
    domain_name = extracted.domain.lower()
    lower_hostname = hostname.lower()

    for brand in BRANDS:
        if domain_name == brand:
            continue

        similarity = ratio(domain_name, brand)

        if brand in lower_hostname or similarity >= 80:
            warnings.append(
                f"Possible brand impersonation: {brand}"
            )
            risk_score += 25
            break

    # Rule 5: Check excessive URL encoding
    encoded_count = url.count("%")

    if encoded_count >= 3:
        warnings.append("Contains excessive URL encoding")
        risk_score += 15

    # Rule 6: Check unusually long URLs
    if len(url) > 100:
        warnings.append("Unusually long URL")
        risk_score += 10

    # Rule 7: Check unusually long hostnames
    if len(hostname) > 50:
        warnings.append("Unusually long hostname")
        risk_score += 10

    # Rule 8: Check misleading @ symbol
    if "@" in url:
        warnings.append("Contains @ symbol that may hide the actual destination")
        risk_score += 20

    return {
        "risk_score": min(risk_score, 100),
        "warnings": warnings
    }
