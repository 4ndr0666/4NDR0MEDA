#!/usr/bin/env python3
"""4NDR0MEDA pin-chain tool — recompute the anchor registry (PIN-CHAIN.md).

Universal Standalone Mode:
  --list             print the active in-repo anchor registry
  verify --local     recompute all active in-repo anchors (default: A13 PROTOCOL.md).
                     Zero external repositories, zero prior repo lineage, and zero
                     optional skill assumptions required; expected result is
                     1/1 OK, 0 FAIL, and 0 UNREACHABLE.
"""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# Active in-repo anchors. Additional repo-specific anchors may be appended here
# per installation under operator adjudication.
ANCHORS = [
    ("A13", "PROTOCOL.md v1.5 (universal)", "PROTOCOL.md",
     "58d343b349db09dbfecb1c8cb5b28d0ad4c8babba9f2a7af367b250ea290b957"),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(label: str, actual: str, expected: str, results: list) -> None:
    results.append((label, "OK" if actual == expected else "FAIL", expected if actual != expected else ""))


def verify_local(results: list) -> None:
    """Verify all active in-repo anchors."""
    for aid, label, relpath, expected in ANCHORS:
        target = HERE / relpath
        if target.exists():
            check(f"{aid} {label}", sha(target.read_bytes()), expected, results)
        else:
            results.append((f"{aid} {label}", "UNREACHABLE", f"{relpath} absent"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "verify"])
    ap.add_argument("--local", action="store_true")
    args = ap.parse_args()

    if args.cmd == "list":
        for aid, label, relpath, value in ANCHORS:
            print(f"{aid}  {label:<32} {value}  ({relpath})")
        return 0

    results: list = []
    verify_local(results)

    fails = 0
    for label, status, note in results:
        line = f"{status:<11} {label}"
        if note:
            line += f"  (expected {note[:16]}…)" if status == "FAIL" else f"  ({note})"
        print(line)
        if status == "FAIL":
            fails += 1
    unreach = sum(1 for _, s, _ in results if s == "UNREACHABLE")
    print(f"PINCHAIN VERIFY: {'FAIL' if fails else 'OK'} — {len(results)} anchors checked, {fails} FAIL, "
          f"{unreach} unreachable")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
