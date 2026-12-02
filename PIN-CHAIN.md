# PIN-CHAIN — 4NDR0MEDA anchor registry

**Rules.** Anchors are append-only. Cross-references are by hash, never URL. Any re-verification mismatch fail-closes: halt, log, re-anchor before any work.

**Universal Standalone Mode:** Default local verification (`python3 tools/pinchain.py verify --local`) evaluates **the universal constitution anchor (`A13`: `PROTOCOL.md` v1.5)**, guaranteeing **1/1 OK, 0 UNREACHABLE, 0 FAIL** on any fresh installation with zero external repository dependencies, zero prior-repository lineage, and zero optional skill assumptions.

| ID | Class | Pins | Value (SHA-256) | Verified | Re-verify |
| --- | --- | --- | --- | --- | --- |
| **A13** | **UNIVERSAL (STANDALONE)** | `PROTOCOL.md` v1.5 — ADOPTED (digest byte-stable since composition; adoption recorded in GENESIS Block 1 at `9057801`) | `58d343b349db09dbfecb1c8cb5b28d0ad4c8babba9f2a7af367b250ea290b957` | composed 2026-10-19 (worklog Task 10); byte-verified == live `PROTOCOL.md` | `sha256sum PROTOCOL.md` |

## Notes

* **Universal Standalone Refactor (2026-12-01):** Excised all external repository dependencies, prior-repository lineage, and optional skill packages from the default anchor registry, bootstrap, setup, and verification tooling. Only the universal constitution (**A13**: `PROTOCOL.md` v1.5) is pinned by default on a fresh installation, ensuring **1/1 OK, 0 UNREACHABLE, 0 FAIL** regardless of target repository.
* **Per-Repository Opt-In:** Target repositories adopting 4NDR0MEDA may append their own project-specific anchors to this table and to `ANCHORS` in `tools/pinchain.py` under operator adjudication, followed by `python3 tools/manifest.py build`.
