from email_parser import extract_urls
from url_scanner import check_url
from file_scanner import check_file

def analyze_email(email_text, attachments=[]):
    report = {"urls": [], "attachments": []}

    # URL checks
    urls = extract_urls(email_text)
    for url in urls:
        verdict = check_url(url)
        report["urls"].append((url, verdict))

    # File checks
    for file in attachments:
        verdict = check_file(file)
        report["attachments"].append((file, verdict))

    return report
