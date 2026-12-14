import hashlib
import importlib.util
from pathlib import Path
import unittest


path = Path(__file__).resolve().parents[1] / 'skills/azure-pr-write/scripts/verify_pr_description.py'
spec = importlib.util.spec_from_file_location('verify_pr_description', path)
verifier = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verifier)


class DescriptionVerificationTests(unittest.TestCase):
    description = '## What Happened\n\nใช้ปีปัจจุบันสำหรับ One-time/Lifetime\n'

    def verify(self, saved, description=None, digest=None):
        text = self.description if description is None else description
        approved = digest or hashlib.sha256(text.encode('utf-8')).hexdigest()
        return verifier.verify_description(text, approved, saved)

    def test_exact_thai_multiline_description_passes(self):
        result = self.verify({'pullRequestId': 123, 'description': self.description})
        self.assertTrue(result['descriptionMatchesExactly'])
        self.assertEqual(result['prId'], 123)

    def test_first_line_truncation_fails(self):
        with self.assertRaisesRegex(ValueError, 'saved PR description differs'):
            self.verify({'description': self.description.splitlines()[0]})

    def test_changed_approved_file_fails_even_if_remote_matches_it(self):
        original_digest = hashlib.sha256(self.description.encode('utf-8')).hexdigest()
        changed = self.description + 'restored user deletion\n'
        with self.assertRaisesRegex(ValueError, 'approval-time hash'):
            self.verify({'description': changed}, changed, original_digest)

    def test_changed_newline_fails(self):
        with self.assertRaisesRegex(ValueError, 'saved PR description differs'):
            self.verify({'description': self.description.replace('\n', '\r\n')})

    def test_missing_trailing_newline_fails(self):
        with self.assertRaisesRegex(ValueError, 'saved PR description differs'):
            self.verify({'description': self.description.rstrip('\n')})

    def test_missing_or_invalid_description_fails(self):
        for saved in [{}, {'description': None}, {'description': 1}, []]:
            with self.subTest(saved=saved), self.assertRaisesRegex(ValueError, 'no description string'):
                self.verify(saved)


if __name__ == '__main__':
    unittest.main()
