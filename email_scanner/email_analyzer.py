
import re
from email import policy
from email.parser import Parser
from html import unescape


def clean_text(text):
    text = unescape(text)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"(?m)^\s*\|?\s*:?-{2,}.*$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_urls(text):
    url_pattern = r"https?://[^\s<>\"']+|www\.[^\s<>\"']+"
    found_urls = re.findall(url_pattern, text, re.IGNORECASE)

    urls = []

    for url in found_urls:
        url = url.rstrip(".,;:!?)]}")

        if url.startswith("www."):
            url = "https://" + url

        if url not in urls:
            urls.append(url)

    return urls


def parse_gmail(raw_email):
    lines = [line.strip() for line in raw_email.splitlines() if line.strip()]

    headers = {
        "from": "",
        "to": "",
        "cc": "",
        "reply_to": "",
        "subject": "",
        "date": ""
    }

    sender_index = -1

    # Extract sender
    for i, line in enumerate(lines):
        match = re.search(
            r"([A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,})",
            line,
            re.I
        )

        if match:
            email_address = match.group(1)
            sender_name = line[:match.start()].strip(" |")

            headers["from"] = (
                f"{sender_name} <{email_address}>"
                if sender_name else email_address
            )

            sender_index = i
            break

    # Extract subject
    for line in lines[:sender_index]:
        candidate = line.strip(" |#")

        if (
            candidate.lower() not in ["inbox", "unsubscribe"]
            and "@" not in candidate
            and len(candidate) > 3
            and not re.match(r"^-+$", candidate)
        ):
            headers["subject"] = candidate
            break

    # Extract date and recipient
    for line in lines:
        date_match = re.search(
            r"\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4}[^|]*",
            line
        )

        if date_match:
            headers["date"] = date_match.group(0).strip()

        if re.search(r"\bto me\b", line, re.I):
            headers["to"] = "Me"

    # Find email body starting point
    body_start = None

    for i, line in enumerate(lines):
        if re.search(r"\bto me\b", line, re.I):
            body_start = i + 1
            break

    if body_start is None and sender_index >= 0:
        body_start = sender_index + 1

    body_lines = lines[body_start:] if body_start is not None else lines

    cleaned_lines = []

    for line in body_lines:
        if line.lower() in ["unsubscribe", "inbox", "to me"]:
            continue

        if re.match(r"^\s*\|?\s*:?-{2,}", line):
            continue

        if "gmail.com/mail/" in line and "image" in line.lower():
            continue

        cleaned_lines.append(line)

    body = clean_text("\n".join(cleaned_lines))

    return headers, body


def parse_email(raw_email):
    if not raw_email or not raw_email.strip():
        raise ValueError("Please paste an email to analyze.")

    has_raw_headers = bool(
        re.search(r"(?im)^From\s*:", raw_email)
    )

    attachments = []

    if has_raw_headers:
        message = Parser(policy=policy.default).parsestr(raw_email)

        headers = {
            "from": str(message.get("From", "")),
            "to": str(message.get("To", "")),
            "cc": str(message.get("Cc", "")),
            "reply_to": str(message.get("Reply-To", "")),
            "subject": str(message.get("Subject", "")),
            "date": str(message.get("Date", ""))
        }

        body_parts = []

        if message.is_multipart():
            for part in message.walk():
                if part.is_multipart():
                    continue

                filename = part.get_filename()
                disposition = part.get_content_disposition()
                content_type = part.get_content_type()

                if filename or disposition == "attachment":
                    payload = part.get_payload(decode=True) or b""

                    attachments.append({
                        "filename": filename or "Unnamed attachment",
                        "content_type": content_type,
                        "size": len(payload)
                    })

                elif content_type == "text/plain":
                    try:
                        body_parts.append(part.get_content())
                    except Exception:
                        pass

                elif content_type == "text/html" and not body_parts:
                    try:
                        body_parts.append(clean_text(part.get_content()))
                    except Exception:
                        pass

        else:
            try:
                content = message.get_content()

                if message.get_content_type() == "text/html":
                    content = clean_text(content)

                body_parts.append(content)

            except Exception:
                body_parts.append(raw_email)

        body = "\n".join(body_parts).strip()

        url_source = body

    else:
        headers, body = parse_gmail(raw_email)

        # Gmail copied text contains links outside the cleaned body
        url_source = raw_email

    urls = extract_urls(url_source)

    return {
        "headers": headers,
        "body": body,
        "urls": urls,
        "attachments": attachments
    }
