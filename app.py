import os
import tempfile

from flask import Flask, send_from_directory, request, jsonify
from werkzeug.utils import secure_filename

from scanner.hybrid_url_detector import analyze_url
from email_scanner.email_analyzer import parse_email
from email_scanner.email_detector import analyze_email
from file_scanner.file_analyzer import analyze_file

server = Flask(__name__, static_folder="static", static_url_path="")


@server.route("/")
def index():
    return send_from_directory("static", "index.html")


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

        result = analyze_file(temp_path)
        result["file_name"] = filename

        return jsonify(result)

    except Exception:
        return jsonify({"error": "Unable to analyze this file."}), 500

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
            
if __name__ == "__main__":
    server.run(debug=True)
