
import hashlib
import io
import os

import exifread
from PIL import Image, UnidentifiedImageError


MAX_FILE_SIZE = 15 * 1024 * 1024
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}

EXTENSIONS = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".webp": "WEBP"
}


def analyze_image(uploaded_file):
    filename = os.path.basename(uploaded_file.filename or "image")
    data = uploaded_file.read()

    if not data:
        raise ValueError("The selected image is empty.")

    if len(data) > MAX_FILE_SIZE:
        raise ValueError("Image size must not exceed 15 MB.")

    md5 = hashlib.md5(data).hexdigest()
    sha256 = hashlib.sha256(data).hexdigest()

    try:
        image = Image.open(io.BytesIO(data))
        image.verify()

        image = Image.open(io.BytesIO(data))

    except (UnidentifiedImageError, OSError, ValueError):
        raise ValueError("The uploaded file is not a valid image.")

    image_format = image.format

    if image_format not in ALLOWED_FORMATS:
        raise ValueError("Only JPG, JPEG, PNG and WEBP images are supported.")

    width, height = image.size

    if width <= 0 or height <= 0:
        raise ValueError("Invalid image dimensions.")

    warnings = []
    risk_score = 0

    extension = os.path.splitext(filename)[1].lower()
    expected_format = EXTENSIONS.get(extension)

    if expected_format and expected_format != image_format:
        warnings.append("File extension does not match the actual image format.")
        risk_score += 25

    if width * height > 40_000_000:
        warnings.append("Image has unusually large dimensions.")
        risk_score += 15

    # EXIF METADATA - DISPLAY ONLY IMPORTANT INFORMATION
    metadata = {}

    important_tags = {
        "Image Make": "Camera Make",
        "Image Model": "Camera Model",
        "Image DateTime": "Date Taken",
        "EXIF DateTimeOriginal": "Date Taken",
        "Image Orientation": "Orientation",
        "Image Software": "Software",
    }

    try:
        exif_data = exifread.process_file(
            io.BytesIO(data),
            details=False
        )

        for tag, label in important_tags.items():
            if tag in exif_data:
                metadata[label] = str(exif_data[tag])

    except Exception:
        warnings.append("Image metadata could not be read.")

    if not metadata:
        warnings.append("No useful EXIF metadata found.")

    # CHECK FOR ADDITIONAL DATA
    if image_format == "JPEG" and not data.rstrip().endswith(b"\xff\xd9"):
        warnings.append("Unexpected data found after the JPEG image.")
        risk_score += 30

    elif image_format == "PNG" and b"IEND" not in data:
        warnings.append("PNG ending marker is missing.")
        risk_score += 30

    elif image_format == "WEBP":
        declared_size = int.from_bytes(data[4:8], "little") + 8

        if declared_size < len(data):
            warnings.append("Additional data found after the WEBP image.")
            risk_score += 30

    # RISK LEVEL
    if risk_score >= 50:
        risk_level = "High"
    elif risk_score >= 20:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "filename": filename,
        "format": image_format,
        "width": width,
        "height": height,
        "size": len(data),
        "md5": md5,
        "sha256": sha256,
        "metadata": metadata,
        "warnings": warnings,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "message": (
            "Potentially suspicious image. Further inspection is recommended."
            if risk_score >= 20
            else "No major suspicious indicators detected."
        )
    }
