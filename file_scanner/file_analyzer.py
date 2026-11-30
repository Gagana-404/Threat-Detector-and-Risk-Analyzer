import os
import hashlib


FILE_SIGNATURES = {
    ".pdf": [b"%PDF-"],
    ".png": [b"\x89PNG\r\n\x1a\n"],
    ".jpg": [b"\xff\xd8\xff"],
    ".jpeg": [b"\xff\xd8\xff"],
    ".zip": [b"PK\x03\x04"],
    ".exe": [b"MZ"],
}


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def identify_file_type(file_path):
    with open(file_path, "rb") as file:
        file_header = file.read(16)

    for extension, signatures in FILE_SIGNATURES.items():
        for signature in signatures:
            if file_header.startswith(signature):
                return extension

    # Identify ordinary UTF-8 text files
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            file.read()
        return ".txt"
    except UnicodeDecodeError:
        return "Unknown"

def analyze_file(file_path):
    extension = os.path.splitext(file_path)[1].lower()
    actual_type = identify_file_type(file_path)
    file_size = os.path.getsize(file_path)
    sha256 = calculate_sha256(file_path)

    warnings = []
    risk_score = 0

    # Check whether the file extension matches its actual type
    if actual_type == "Unknown":
        warnings.append("File type could not be identified.")
        risk_score += 20

    elif extension != actual_type:
        warnings.append("File extension does not match its actual type.")
        risk_score += 40

    # Check for executable files
    if actual_type == ".exe" or extension == ".exe":
        warnings.append("Executable file detected. It may contain executable code.")
        risk_score += 20

    # Check for unusually large files (over 50 MB)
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
        "sha256": sha256,
        "risk_score": risk_score,
        "result": result,
        "warnings": warnings
    }