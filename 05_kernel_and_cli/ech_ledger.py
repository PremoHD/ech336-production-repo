#!/usr/bin/env python3
"""ECH336 Quad-Frame parser + append-only Merkle ledger + CLI."""
import hashlib
import json
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

LEDGER_PATH = Path(__file__).parent / "ech336.ledger.jsonl"

@dataclass
class QuadFrame:
    actor: str
    state: str
    action: str
    target: str

    @classmethod
    def parse(cls, s: str) -> "QuadFrame":
        parts = s.strip().split("|")
        if len(parts) != 4:
            raise ValueError(f"QuadFrame requires exactly 4 pipe-separated fields, got {len(parts)}")
        return cls(*parts)

    def canonical(self) -> str:
        return f"{self.actor}|{self.state}|{self.action}|{self.target}"

class MerkleLedger:
    def __init__(self, path: Path = LEDGER_PATH):
        self.path = path
        self.entries: List[dict] = []
        if path.exists():
            for line in path.read_text().splitlines():
                if line.strip():
                    self.entries.append(json.loads(line))

    def _hash(self, prev: str, canonical: str) -> str:
        return hashlib.sha256(f"{prev}:{canonical}".encode()).hexdigest()

    def append(self, frame_str: str) -> str:
        frame = QuadFrame.parse(frame_str)
        prev = self.entries[-1]["hash"] if self.entries else "GENESIS"
        h = self._hash(prev, frame.canonical())
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "frame": frame.canonical(),
            "prev": prev,
            "hash": h,
        }
        self.entries.append(entry)
        with self.path.open("a") as f:
            f.write(json.dumps(entry) + "\n")
        return h

    def verify(self) -> bool:
        prev = "GENESIS"
        for e in self.entries:
            expected = self._hash(prev, e["frame"])
            if e["hash"] != expected or e["prev"] != prev:
                return False
            prev = e["hash"]
        return True

    def rollback_to(self, target_hash: str):
        idx = next((i for i, e in enumerate(self.entries) if e["hash"] == target_hash), None)
        if idx is None:
            raise ValueError("hash not found")
        self.entries = self.entries[: idx + 1]
        self.path.write_text("\n".join(json.dumps(e) for e in self.entries) + ("\n" if self.entries else ""))

def main():
    if len(sys.argv) < 2:
        print("Usage: ech_ledger.py inject|verify|settle-friday <frame>")
        sys.exit(1)
    cmd = sys.argv[1]
    ledger = MerkleLedger()
    if cmd == "inject":
        h = ledger.append(sys.argv[2])
        print(h)
    elif cmd == "verify":
        print("OK" if ledger.verify() else "BROKEN")
    elif cmd == "settle-friday":
        h = ledger.append("ECH336|ACTIVE|SETTLE|FRIDAY")
        print(h)
    else:
        print("unknown command")
        sys.exit(1)

if __name__ == "__main__":
    main()
