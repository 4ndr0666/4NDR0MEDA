### Architecture
#### 1. Standalone self-contained architecture
| Layer | Location | Status | Owns |
| ------ | ------ | ------ | ------ |
| Protocol + tooling | `4ndr0666/4NDR0MEDA` (this repo root, `tools/`, `prompts/`, `runbooks/`) | **CANONICAL** | protocol, pin-chain, tools, prompts, runbooks |
| Working state | `memory/` & `sessions/` (local to this repo) | **CANONICAL** | working state, sessions, findings, ledger, echoes |

Design invariants:
1.  **Zero external repository dependencies.**  All integrity verification (`MANIFEST.sha256` and `PIN-CHAIN.md` universal anchor `A13`) executes locally against files inside this repository.
2.  **Working state is local.**  Sessions archived at close, pinned by `sessions/MANIFEST.sha256`; state and decisions live in `memory/` and are governed by `PROTOCOL.md` v1.5.
3.  **Hash-pinned cross-references.**  Cross-references are **by commit hash or in-repo path, never external URL** — a URL can change what it serves; a hash cannot change what it names.
#### 2. The boot pipeline (A.N.D.R.O.)
`bootstrap.sh` phases P0–P5: preflight (tools, mode-churn defense) → scaffold (local branch protection check) → state (initialize local `memory/` state; zero external repo calls) → tools (compile everything; exporter self-check) → verify (manifest + pinchain + presence gates — **the gate**) → report (state echo). Idempotent and journaled: re-runs skip completed phases; `--dry-run` writes nothing.
#### 3. The two layers that share the name
The operator's standing distinction, made explicit (2026-10-28 polish pass):
1.  **4NDR0MEDA the memory build**  — the continuity protocol you are reading: the standalone substrate, the anchor chain, the bootstrap, the receipt discipline. This repository. Its claim class is *recomputability*: every integrity claim is checkable by any party from this repository alone.
2.  **4NDR0MEDA the tensor-integrated architecture**  — the Phase Tensor Engine (PTE) and the verifiable archival state custody tier specified in Paper-2 v1.7: the state tuple promoted to a first-class archival atom under custody (manifest schema, restorability typing Π_exec, hash-chained counters, fail-closed receipts), and the complex-sesquilinear steering interface (𝒜_ij = q_i†k_j; v_steered = e^{iĤ_intent Δt} v_residual; the projective unit-ray ‖Ψ‖₂ = 1). The manuscript is ARGON final-gate certified (draft-3.1) and staged for its arXiv deposit.
The two layers are one program: the paper's verification tier (its §5) is the protocol's evidence standard applied to a new object class (state, not text), and the protocol's own record is the paper's §6 case study. Neither layer makes the other's claims — the protocol makes no capability claims, and the paper's architecture claims ride their own gate (ARGON) rather than this repo's anchors.
#### 4. Verification surface
*  `MANIFEST.sha256` — the integrity layer over this tree (self-stamping: excludes only itself; build/verify via `tools/manifest.py`).
*  `PIN-CHAIN.md` + `tools/pinchain.py` — the universal anchor registry (`A13`: `PROTOCOL.md` v1.5) and its tri-state verifier (`OK` / `FAIL` / `UNREACHABLE`).
*  `.github/workflows/verify.yml` — the same two gates re-executed on every push and weekly: the integrity claims are not just stated, they are continuously recomputed.
*  See [verification.md](verification.md) for the grammar.
