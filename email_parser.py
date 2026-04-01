import re

def extract_urls(email_body):
    """Extracts all URLs from email body"""
    url_pattern = r'(https?://[^\s]+)'
    return re.findall(url_pattern, email_body)
