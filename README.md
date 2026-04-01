# MailSecurity

Email and attachment security scanner using VirusTotal API.

## Features

- **URL Scanning** - Extracts and scans URLs from email bodies
- **File Scanning** - Analyzes email attachments for threats
- **Threat Reports** - Color-coded results (Safe, Suspicious, Malicious)

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Get a VirusTotal API key from [virustotal.com](https://www.virustotal.com)
2. Add your API key to `url_scanner.py` and `file_scanner.py`:
   ```python
   VT_API_KEY = "your-api-key-here"
   ```

## Usage

```bash
python main.py
```

## Project Structure

| File | Description |
|------|-------------|
| `main.py` | Entry point, displays scan results |
| `analyzer.py` | Orchestrates email/attachment scanning |
| `email_parser.py` | Extracts URLs from email text |
| `url_scanner.py` | Scans URLs via VirusTotal API |
| `file_scanner.py` | Scans files via VirusTotal API |

## Disclaimer

This tool is for educational and defensive security purposes only. Always use responsibly.
