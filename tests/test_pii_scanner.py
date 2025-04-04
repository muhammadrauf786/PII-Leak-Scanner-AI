import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from pii_scanner import scan_line

class TestPIIScanner(unittest.TestCase):
    def test_ssn(self):
        line = "My social is 123-45-6789"
        findings, r_line = scan_line(line, 1, False, True)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]['type'], 'SSN')
        self.assertIn("[REDACTED_SSN]", r_line)

    def test_email(self):
        line = "Contact me at test@example.com."
        findings, r_line = scan_line(line, 1, False, True)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]['type'], 'Email')
        self.assertIn("[REDACTED_EMAIL]", r_line)

if __name__ == '__main__':
    unittest.main()
