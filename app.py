
import os
import tempfile
import hashlib

from flask import Flask, send_from_directory, request, jsonify
from werkzeug.utils import secure_filename

from scanner.hybrid_url_detector import analyze_url
from email_scanner.email_analyzer import parse_email
from email_scanner.email_detector import analyze_email
from file_scanner.file_analyzer import analyze_file
from image_scanner.image_analyzer import analyze_image
from qr_scanner.qr_analyzer import analyze_qr


server = Flask(__name__, static_folder="static", static_url_path="")


@server.route("/")
def index():
    return send_from_directory("static", "index.html")


# URL SCANNER
@server.route("/scan-url", methods=["POST"])
def scan_url():
    data = request.get_json()

    if not data or not data.get("url"):
        return jsonify({"error": "Please enter a URL"}), 400

    url = data["url"].strip()

    try:
        result = analyze_url(url)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# EMAIL SCANNER
@server.route("/scan-email", methods=["POST"])
def scan_email():
    data = request.get_json()

    if not data or not data.get("email"):
        return jsonify({"error": "Please paste an email to analyze"}), 400

    raw_email = data["email"]

    try:
        parsed_email = parse_email(raw_email)
        result = analyze_email(parsed_email)

        return jsonify({
            "headers": parsed_email["headers"],
            "body": parsed_email["body"],
            "urls": parsed_email["urls"],
            "attachments": parsed_email["attachments"],
            "analysis": result
        })

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# FILE SCANNER
@server.route("/scan-file", methods=["POST"])
def scan_file():
    if "file" not in request.files:
        return jsonify({"error": "Please upload a file."}), 400

    uploaded_file = request.files["file"]

    if not uploaded_file.filename:
        return jsonify({"error": "Please select a file."}), 400

    filename = secure_filename(uploaded_file.filename)
    extension = os.path.splitext(filename)[1].lower()

    allowed_extensions = {
        ".pdf", ".txt", ".zip", ".exe",
        ".jpg", ".jpeg", ".png"
    }

    if extension not in allowed_extensions:
        return jsonify({"error": "This file type is not supported."}), 400

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:
            temp_path = temp_file.name

        uploaded_file.save(temp_path)

        # Verify MD5 of the uploaded file
        with open(temp_path, "rb") as f:
            uploaded_md5 = hashlib.md5(f.read()).hexdigest()

        print("UPLOADED FILE MD5:", uploaded_md5)

        # Analyze the original uploaded file
        result = analyze_file(temp_path)

        result["file_name"] = filename

        # Compare MD5 values
        print("ANALYZER MD5:", result.get("md5"))

        return jsonify(result)

    except Exception:
        server.logger.exception("File scanning failed")
        return jsonify({
            "error": "Unable to analyze this file."
        }), 500

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# IMAGE SCANNER
@server.route("/scan-image", methods=["POST"])
def scan_image():
    if "image" not in request.files:
        return jsonify({"error": "Please select an image."}), 400

    uploaded_file = request.files["image"]

    if not uploaded_file.filename:
        return jsonify({"error": "No image selected."}), 400

    try:
        result = analyze_image(uploaded_file)

        if "error" in result:
            return jsonify(result), 400

        return jsonify(result)

    except Exception:
        server.logger.exception("Image scanning failed")
        return jsonify({
            "error": "Unable to analyze this image."
        }), 500


# QR SCANNER
@server.route("/scan-qr", methods=["POST"])
def scan_qr():
    if "qr_image" not in request.files:
        return jsonify({"error": "Please upload a QR code image."}), 400

    uploaded_file = request.files["qr_image"]

    if not uploaded_file.filename:
        return jsonify({"error": "Please select an image."}), 400

    try:
        result = analyze_qr(uploaded_file)
        return jsonify(result)

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except Exception:
        server.logger.exception("QR scanning failed")
        return jsonify({"error": "Unable to scan QR code."}), 500


if __name__ == "__main__":
    server.run(debug=True)
