
import os
import hashlib
import json

FILE_SIGNATURES = {
    ".pdf": [b"%PDF-"],
    ".png": [b"\x89PNG\r\n\x1a\n"],
    ".jpg": [b"\xff\xd8\xff"],
    ".jpeg": [b"\xff\xd8\xff"],
    ".zip": [b"PK\x03\x04"],
    ".exe": [b"MZ"],
}

HASH_DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "known_malware_hashes.json"
)


def load_malware_hashes():
    try:
        with open(HASH_DATABASE_PATH, "r") as file:
            return set(json.load(file))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def calculate_hashes(file_path):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            md5.update(chunk)
            sha256.update(chunk)

    return md5.hexdigest(), sha256.hexdigest()


def identify_file_type(file_path):
    with open(file_path, "rb") as file:
        file_header = file.read(16)

    for extension, signatures in FILE_SIGNATURES.items():
        for signature in signatures:
            if file_header.startswith(signature):
                return extension

    return "Unknown"


def analyze_file(file_path):
    extension = os.path.splitext(file_path)[1].lower()
    actual_type = identify_file_type(file_path)
    file_size = os.path.getsize(file_path)

    md5, sha256 = calculate_hashes(file_path)

    warnings = []
    risk_score = 0

    known_hashes = load_malware_hashes()
    malware_detected = sha256 in known_hashes

    if malware_detected:
        warnings.append("Known malware detected: SHA-256 hash matched.")
        risk_score += 100

    if actual_type == "Unknown":
        warnings.append("File type could not be identified.")
        risk_score += 20

    elif extension != actual_type:
        warnings.append("File extension does not match its actual type.")
        risk_score += 40

    if actual_type == ".exe" or extension == ".exe":
        warnings.append("Executable file detected. It may contain executable code.")
        risk_score += 20

    if file_size > 50 * 1024 * 1024:
        warnings.append("File size exceeds 50 MB.")
        risk_score += 10

    risk_score = min(risk_score, 100)

    if risk_score >= 50:
        result = "High Risk"
    elif risk_score >= 20:
        result = "Suspicious"
    else:
        result = "No known threat detected"

    return {
        "file_name": os.path.basename(file_path),
        "file_size": file_size,
        "file_extension": extension,
        "actual_file_type": actual_type,
        "md5": md5,
        "sha256": sha256,
        "risk_score": risk_score,
        "result": result,
        "warnings": warnings
    }
