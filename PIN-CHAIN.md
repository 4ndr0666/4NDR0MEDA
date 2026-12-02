# PIN-CHAIN — 4NDR0MEDA anchor registry

**Rules.** Anchors are append-only. Cross-references are by hash, never URL. Any re-verification mismatch fail-closes: halt, log, re-anchor before any work.

**Universal Standalone Mode:** Local verification (`python3 tools/pinchain.py verify --local`) evaluates the universal constitution anchor (**`A13`: `PROTOCOL.md` v1.5**), guaranteeing **1/1 OK, 0 UNREACHABLE, 0 FAIL** on any fresh installation with zero external repository dependencies, zero prior-repo lineage, and zero optional skill assumptions.

| ID | Class | Pins | Value (SHA-256) | Verified | Re-verify |
| --- | --- | --- | --- | --- | --- |
| **A13** | **UNIVERSAL (STANDALONE)** | `PROTOCOL.md` v1.5 — ADOPTED | `34fdbf9879cd07cefd2ffbc5bd304443d255f199bc971c3a2a476876bb3c516d` | standalone update 2026-12-01; byte-verified == live `PROTOCOL.md` | `sha256sum PROTOCOL.md` |

## Notes

* **Universal Standalone Baseline (2026-12-01):** `A13` (`PROTOCOL.md` v1.5) is the sole default anchor shipped in `4NDR0MEDA`, ensuring any fresh repository installation verifies **1/1 OK, 0 UNREACHABLE, 0 FAIL** out of the box.
* **Per-Repository Opt-In Anchors:** Target repositories adopting `4NDR0MEDA` may append project-specific in-repo anchors to `tools/pinchain.py` and this registry table under operator adjudication (see `README.md` W8), followed by `python3 tools/manifest.py build`.
