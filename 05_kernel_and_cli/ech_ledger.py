import argparse
import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

@dataclass(frozen=True)
class QuadFrame:
    actor: str
    state: str
    action: str
    target: str

    @classmethod
    def parse(cls, s: str) -> "QuadFrame":
        parts = [p.strip() for p in s.split("|")]
        if len(parts) != 4:
            raise ValueError(f"QuadFrame requires exactly 4 fields, got {len(parts)}: {s!r}")
        return cls(*parts)

    def canonical(self) -> str:
        return f"{self.actor}|{self.state}|{self.action}|{self.target}"

class MerkleLedger:
    def __init__(self, path: Optional[Path] = None):
        self.path = path or Path("ech336.ledger.jsonl")
        self.entries: List[Dict[str, Any]] = []
        if self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line:
                    self.entries.append(json.loads(line))

    def _digest(self, prev: str, canonical: str) -> str:
        return hashlib.sha256(f"{prev}:{canonical}".encode("utf-8")).hexdigest()

    def append(self, frame: str | QuadFrame) -> str:
        if isinstance(frame, str):
            frame = QuadFrame.parse(frame)
        prev = self.entries[-1]["hash"] if self.entries else "GENESIS"
        h = self._digest(prev, frame.canonical())
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "frame": frame.canonical(),
            "prev": prev,
            "hash": h,
        }
        self.entries.append(entry)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, separators=(",", ":")) + "\n")
        return h

    def verify(self) -> bool:
        prev = "GENESIS"
        for e in self.entries:
            if e.get("prev") != prev:
                return False
            expected = self._digest(prev, e["frame"])
            if e.get("hash") != expected:
                return False
            prev = e["hash"]
        return True

    def rollback_to(self, target_hash: str) -> None:
        idx = next((i for i, e in enumerate(self.entries) if e["hash"] == target_hash), None)
        if idx is None:
            raise ValueError(f"hash not found: {target_hash}")
        self.entries = self.entries[: idx + 1]
        body = "\n".join(json.dumps(e, separators=(",", ":")) for e in self.entries)
        self.path.write_text(body + ("\n" if body else ""), encoding="utf-8")

def main() -> None:
    parser = argparse.ArgumentParser(prog="ech_ledger")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_inject = sub.add_parser("inject")
    p_inject.add_argument("frame")
    sub.add_parser("verify")
    sub.add_parser("settle-friday")
    args = parser.parse_args()
    ledger = MerkleLedger()
    if args.cmd == "inject":
        print(ledger.append(args.frame))
    elif args.cmd == "verify":
        print("OK" if ledger.verify() else "BROKEN")
    elif args.cmd == "settle-friday":
        print(ledger.append("ECH336|ACTIVE|SETTLE|FRIDAY"))

if __name__ == "__main__":
    main()
