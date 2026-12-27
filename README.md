# PII Leak Scanner AI: Three Patterns, Honest Limits

A small Python teaching example that scans one UTF-8 text file line by line for SSN, sixteen digit card, and email shapes, prints JSON findings, and can write a redacted copy. Optional model verification is available. It is not a compliance control and a clean report does not mean a file is safe to share.

Full write-up: https://muhammadrauf.com/pii-leak-scanner-python-redaction/

## Honest scope, read first

Checked on 2026-12-27 with synthetic values only and both unit tests, no live model call. Impossible SSN shapes are flagged because there are no SSA validity rules. Sixteen digit sequences are flagged without a Luhn checksum, while fifteen, thirteen, and nineteen digit card shapes are missed. Phone numbers, passport style IDs, IBANs, API keys, names, addresses, and dates of birth have no recognizers. The JSON report prints full matched values, so logs and artifacts become another copy of the leak. Verification sends each match plus fifty characters on each side to an external model, and a reply containing the substring REAL, including NOT REAL, counts as real. Missing library, key, or API failure keeps every finding. Redaction uses global string replace, writes beside the original, and overwrites silently. Binary or non UTF-8 input and directory paths crash with tracebacks. Findings exit zero.

## Features

- Regex detection for SSN, sixteen digit card, and email shapes
- Typed redaction placeholders in a copied file
- Optional model context verification with fail safe fallback
- JSON findings with type and line number
- Two unit tests covering SSN and email redaction

## Installation

```bash
git clone https://github.com/muhammadrauf786/PII-Leak-Scanner-AI.git
cd PII-Leak-Scanner-AI
pip install -r requirements.txt
python src/pii_scanner.py --file path/to/logs.txt --redact
```

Python 3.9 or newer. Use synthetic data for learning. Do not use the verify flag on real personal data without explicit approval for external model processing, because matched values and context leave the machine.

## Safer scanning workflow

1. Approve the data route, report audience, retention, and deletion before scanning.
2. Scan locally with validated recognizers, custom internal ID rules, and NER for names and addresses.
3. Report masked previews, spans, rules, confidence, and counts, never full values.
4. Handle dummy data with documented test ranges and expiring allowlists.
5. Redact by span, rescan the output, restrict permissions, and handle the original under retention rules.
6. Gate pipelines with distinct exit codes for clean, findings, and scanner error.

## Testing

```bash
python -m unittest discover -s tests -v
```

Two tests pass. Needed coverage: invalid SSN ranges, card lengths, Luhn failures, missing entity families, embedded values, multiline fields, binary input, planted instructions, and model failure replies.

## Limitations

- Three shapes only, no validity or checksum checks, no unstructured PII
- Full matched values printed in the report
- Verification exports match and context, substring reply test, one call per match
- One UTF-8 file, line based, silent overwrite, findings exit zero

## Contributing

See CONTRIBUTING.md. Synthetic data only, evidence and honest coverage before new entity claims.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
