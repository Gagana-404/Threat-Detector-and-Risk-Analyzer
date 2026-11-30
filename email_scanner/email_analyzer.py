
import re
from email import policy
from email.parser import Parser
from html import unescape


def parse_email(raw_email):
    if not raw_email or not raw_email.strip():
        raise ValueError("Please paste an email to analyze.")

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
    attachments = []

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
                    html = part.get_content()
                    body_parts.append(
                        re.sub(r"<[^>]+>", " ", unescape(html))
                    )
                except Exception:
                    pass

    else:
        try:
            content = message.get_content()
            if message.get_content_type() == "text/html":
                content = re.sub(
                    r"<[^>]+>", " ", unescape(content)
                )
            body_parts.append(content)
        except Exception:
            body_parts.append(raw_email)

    body = "\n".join(body_parts).strip()

    url_pattern = r"https?://[^\s<>\"']+|www\.[^\s<>\"']+"
    found_urls = re.findall(url_pattern, body, re.IGNORECASE)

    urls = []
    for url in found_urls:
        url = url.rstrip(".,;:!?)]}")
        if url.startswith("www."):
            url = "https://" + url

        if url not in urls:
            urls.append(url)

    return {
        "headers": headers,
        "body": body,
        "urls": urls,
        "attachments": attachments
    }
