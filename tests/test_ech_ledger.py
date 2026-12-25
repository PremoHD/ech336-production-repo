import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "05_kernel_and_cli"))
from ech_ledger import MerkleLedger, QuadFrame

class TestMerkleLedger(unittest.TestCase):
    def test_append_verify_rollback(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "test.ledger.jsonl"
            ledger = MerkleLedger(path)
            h1 = ledger.append("ECH336|ACTIVE|GENESIS|ROOT")
            h2 = ledger.append("ECH336|ACTIVE|APPEND|EVENT")
            self.assertTrue(ledger.verify())
            self.assertNotEqual(h1, h2)
            ledger.rollback_to(h1)
            self.assertTrue(ledger.verify())
            self.assertEqual(len(ledger.entries), 1)

    def test_quad_frame(self):
        f = QuadFrame.parse("A|B|C|D")
        self.assertEqual(f.canonical(), "A|B|C|D")

if __name__ == "__main__":
    unittest.main()
