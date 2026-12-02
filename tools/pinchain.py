#!/usr/bin/env python3
"""4NDR0MEDA pin-chain tool — recompute the anchor registry (PIN-CHAIN.md).

Universal Standalone Mode:
  --list             print the universal standalone anchor registry
  verify --local     recompute all registered in-repo anchors.
                     Default universal anchor: A13 (PROTOCOL.md v1.5).
                     Zero external repositories, zero prior-repo lineage, and
                     zero optional skill assumptions; expected result is
                     OK, 0 FAIL, and 0 UNREACHABLE.
"""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# Universal in-repo anchor registry.
# Additional per-repository anchors can be appended locally as (id, label, sha256, relpath).
ANCHORS = [
    (
        "A13",
        "PROTOCOL.md v1.5 (universal)",
        "34fdbf9879cd07cefd2ffbc5bd304443d255f199bc971c3a2a476876bb3c516d",
        "PROTOCOL.md",
    ),
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_local(results: list) -> None:
    """Verify all registered in-repo anchors."""
    for aid, label, expected, relpath in ANCHORS:
        target = HERE / relpath
        if target.exists():
            actual = sha(target.read_bytes())
            results.append((
                f"{aid} {label}",
                "OK" if actual == expected else "FAIL",
                expected if actual != expected else "",
            ))
        else:
            results.append((f"{aid} {label}", "UNREACHABLE", f"{relpath} absent"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "verify"])
    ap.add_argument("--local", action="store_true")
    args = ap.parse_args()

    if args.cmd == "list":
        for aid, label, value, relpath in ANCHORS:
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
