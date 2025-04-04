# Product Requirements Document (PRD)

**Project Title:** Smart PII Leak Finder
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Compliance Officers, Security Teams.

## 1. Executive Summary & Objective
The Smart PII Leak Finder is an educational white-hat tool that scans text files, CSVs, or logs to identify exposed Personally Identifiable Information (PII) such as SSNs, credit card numbers, or API keys. It employs traditional regex pattern matching for speed, followed by LLM-based verification to reduce false positives.

## 2. Core Features & Capabilities
- **Regex PII Detection:** High-speed initial pass to find potential SSNs, emails, credit card formats, and secret keys.
- **LLM Verification:** Deep scans the contextual surroundings of the matches to confirm if they are genuine PII or dummy/test data.
- **Redaction Mode:** A flag to output a sanitized version of the document with PII masked (e.g., `[REDACTED_SSN]`).
- **Detailed JSON Report:** Exports findings, severity, and context.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `re`, `json`

### 3.1 Required Directory Structure
```text
PII_Leak_Scanner_AI/
├── PII_Leak_Scanner_AI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── pii_scanner.py
└── tests/
    └── test_pii_scanner.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Privacy and compliance focused.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initialize Smart PII Leak Finder project`.
  - **Commit 2:** Message: `Implement regex matching for CC, SSN, and Emails`.
  - **Commit 3:** Message: `Integrate AI context verification and redaction logic`.

## 5. Security & Edge Cases
- **White-Hat Educational Disclaimer:** Clearly state the tool should not be used on production PII without compliance approval.
- **Local Fallback:** LLM API should only be queried with the surrounding *context* text to avoid sending sensitive plaintext directly if possible, or explicitly warn the user.
