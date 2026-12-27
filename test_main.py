import unittest
from main import analyze
class TestLog(unittest.TestCase):
    def test_counts(self):
        line="sshd: Failed password for invalid user demo from 192.0.2.1 port 1234 ssh2"
        out=analyze([line,line,"invalid"],2)
        self.assertEqual(out["failed_attempts"],2)
        self.assertEqual(out["review_sources"],["192.0.2.1"])
    def test_invalid_ip(self):
        self.assertEqual(analyze(["Failed password for demo from bad port 22"])["failed_attempts"],0)
