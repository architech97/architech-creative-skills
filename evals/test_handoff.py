"""Exercise package-integrity failure paths with synthetic local files."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'architech-creative'
FIXTURE = SKILL / 'examples'

class HandoffTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name) / 'payload'
        shutil.copytree(FIXTURE, self.root)
        self.manifest = json.loads((self.root / 'handoff.json').read_text())

    def run_check(self, gate=True):
        path = self.root / 'handoff.json'
        path.write_text(json.dumps(self.manifest))
        args = [sys.executable, str(SKILL / 'scripts' / 'check_handoff.py'), str(self.root), str(path)]
        return subprocess.run(args + (['--qa-gate'] if gate else []), capture_output=True, text=True)

    def assert_fails_with(self, message):
        result = self.run_check()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(message, result.stdout)

    def test_valid(self):
        self.assertEqual(self.run_check().returncode, 0)

    def test_altered_file(self):
        (self.root / 'sample-note.txt').write_text('changed')
        self.assert_fails_with('checksum mismatch')

    def test_missing_file(self):
        (self.root / 'sample-note.txt').unlink()
        self.assert_fails_with('missing, non-regular or linked payload')

    def test_unverified_is_draft_only(self):
        self.manifest['checks'][0]['status'] = 'not-verified'
        self.assertEqual(self.run_check(gate=False).returncode, 0)
        self.assert_fails_with('required check is not passed')

    def test_unknown_rights(self):
        self.manifest['artifacts'][0]['rights'] = 'unknown'
        self.assert_fails_with('rights not cleared')

    def test_duplicate_id_and_path(self):
        self.manifest['artifacts'].append(copy.deepcopy(self.manifest['artifacts'][0]))
        self.assert_fails_with('duplicate ID')
        self.assert_fails_with('duplicate payload path')

    def test_outside_path(self):
        self.manifest['artifacts'][0]['path'] = '../sample-note.txt'
        self.assert_fails_with('relative payload file')

    def test_symlink(self):
        payload = self.root / 'sample-note.txt'
        payload.rename(self.root / 'actual.txt')
        payload.symlink_to('actual.txt')
        self.assert_fails_with('linked payload')

if __name__ == '__main__':
    unittest.main()
