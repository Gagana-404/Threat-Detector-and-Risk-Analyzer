
import re
import math
import ipaddress
import tldextract
from collections import Counter
from urllib.parse import urlparse


SUSPICIOUS_WORDS = [
    'login', 'verify', 'update', 'secure',
    'account', 'password', 'banking',
    'signin', 'confirm', 'wallet'
]

# Avoid unexpected network requests while extracting domains.
extract_domain = tldextract.TLDExtract(suffix_list_urls=())


def extract_features(url):
    url = str(url).strip()

    if not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*://', url):
        url = 'https://' + url

    try:
        parsed = urlparse(url)
        domain = parsed.hostname or ''
    except ValueError:
        parsed = urlparse('')
        domain = ''

    lower_url = url.lower()

    letters = sum(c.isalpha() for c in url)
    digits = sum(c.isdigit() for c in url)
    special = sum(not c.isalnum() for c in url)
    total = max(len(url), 1)

    try:
        ipaddress.ip_address(domain)
        is_ip = 1
    except ValueError:
        is_ip = 0

    # Registered domain and subdomain extraction
    extracted = extract_domain(domain)
    registered_domain = (
        f"{extracted.domain}.{extracted.suffix}"
        if extracted.domain and extracted.suffix
        else domain
    )

    subdomain_count = (
        len(extracted.subdomain.split('.'))
        if extracted.subdomain
        else 0
    )

    # Character entropy
    counts = Counter(url)
    entropy = -sum(
        (count / total) * math.log2(count / total)
        for count in counts.values()
    )

    features = {
        'url_length': len(url),
        'domain_length': len(domain),
        'dot_count': url.count('.'),
        'hyphen_count': url.count('-'),
        'at_count': url.count('@'),
        'https': int(parsed.scheme.lower() == 'https'),
        'ip_address': is_ip,
        'subdomain_count': subdomain_count,

        'suspicious_words': sum(
            word in lower_url for word in SUSPICIOUS_WORDS
        ),

        'special_characters': sum(
            url.count(char) for char in ['%', '=', '&', '?', '_']
        ),

        'digit_count': digits,
        'letter_count': letters,
        'special_count': special,

        'digit_ratio': digits / total,
        'letter_ratio': letters / total,
        'special_ratio': special / total,

        'slash_count': url.count('/'),
        'underscore_count': url.count('_'),
        'equal_count': url.count('='),
        'question_count': url.count('?'),
        'ampersand_count': url.count('&'),

        'entropy': entropy,
        'path_length': len(parsed.path),
        'query_length': len(parsed.query)
    }

    return features
