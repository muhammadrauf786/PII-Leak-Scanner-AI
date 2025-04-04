import argparse
import re
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

PII_PATTERNS = {
    "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
    "CreditCard": r"\b(?:\d{4}[ -]?){3}\d{4}\b",
    "Email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
}

def verify_context(text: str) -> bool:
    """Uses LLM to verify if the context surrounding the match implies a real leak."""
    if not openai:
        return True # Fallback to true if no AI
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return True

    openai.api_key = api_key
    prompt = f"Does the following text appear to contain real, sensitive PII, or is it obvious dummy/test data? Answer 'REAL' or 'DUMMY'.\n\nText: {text}"
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a data privacy compliance scanner."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=10
        )
        return 'REAL' in response.choices[0].message.content.upper()
    except Exception:
        return True

def scan_line(line: str, line_num: int, verify: bool, redact: bool):
    findings = []
    redacted_line = line
    
    for pii_type, pattern in PII_PATTERNS.items():
        matches = re.finditer(pattern, line)
        for match in matches:
            found_text = match.group()
            
            is_real = True
            if verify:
                # Provide a window of 50 chars for context
                start_ctx = max(0, match.start() - 50)
                end_ctx = min(len(line), match.end() + 50)
                is_real = verify_context(line[start_ctx:end_ctx])
            
            if is_real:
                findings.append({"type": pii_type, "line": line_num, "text": found_text})
                if redact:
                    redacted_line = redacted_line.replace(found_text, f"[REDACTED_{pii_type.upper()}]")
                    
    return findings, redacted_line

def main():
    parser = argparse.ArgumentParser(description="Smart PII Leak Finder")
    parser.add_argument("--file", type=str, required=True, help="File to scan")
    parser.add_argument("--verify", action="store_true", help="Use AI to verify findings")
    parser.add_argument("--redact", action="store_true", help="Output a redacted version of the file")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: {args.file} not found.")
        sys.exit(1)

    all_findings = []
    redacted_lines = []

    with open(args.file, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            findings, r_line = scan_line(line, i, args.verify, args.redact)
            all_findings.extend(findings)
            redacted_lines.append(r_line)

    print(json.dumps(all_findings, indent=2))
    
    if args.redact:
        out_file = args.file + ".redacted"
        with open(out_file, 'w', encoding='utf-8') as f:
            f.writelines(redacted_lines)
        print(f"\nRedacted file saved to {out_file}")

if __name__ == "__main__":
    main()
