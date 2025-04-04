# Smart PII Leak Finder

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Smart PII Leak Finder is a Python CLI tool that scans files for exposed Personally Identifiable Information (PII) such as SSNs, Credit Cards, or Emails. It uses traditional regex for fast pattern matching and can optionally use OpenAI to verify if the context implies a genuine leak or dummy data. It also supports redacting found PII from text files.

## Features
- Fast regex matching for common PII.
- AI Verification to reduce false positives.
- Redaction mode (e.g., `[REDACTED_SSN]`).
- Detailed JSON reporting.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` for AI Verification.

## Usage
Basic scan:
```bash
python src/pii_scanner.py --file path/to/logs.txt
```

Scan with AI verification and redaction:
```bash
python src/pii_scanner.py --file path/to/logs.txt --verify --redact
```
