import hashlib
import json
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "05_kernel_and_cli"))
from ech_ledger import QuadFrame, MerkleLedger

def test_quad_frame_parse():
    frame = QuadFrame.parse("ECH336|ACTIVE|VERIFY|LEDGER")
    assert frame.actor == "ECH336"
    assert frame.state == "ACTIVE"
    assert frame.action == "VERIFY"
    assert frame.target == "LEDGER"

def test_merkle_chain():
    ledger = MerkleLedger()
    h1 = ledger.append("ECH336|ACTIVE|GENESIS|ROOT")
    h2 = ledger.append("ECH336|ACTIVE|APPEND|EVENT")
    assert h1 != h2
    assert ledger.verify()

def test_rollback():
    ledger = MerkleLedger()
    ledger.append("ECH336|ACTIVE|A|1")
    h = ledger.append("ECH336|ACTIVE|B|2")
    ledger.rollback_to(h)
    assert ledger.verify()

if __name__ == "__main__":
    test_quad_frame_parse()
    test_merkle_chain()
    test_rollback()
    print("OK")
