# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Eight-Qubit Solid Factorizations, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v1.0.0` (2026-12-02)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `13d6a017eb641c1192173a01d5d66a909249df07` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `6b5a125ebd216fdc085673725f3a5e2f9eba1dd109136ede80f7c63c556e81d4` |
| arXiv / Source Bundle SHA-256 | `c3c1c923e8d98faff8185bce9f6d45af40a91cbbc9480ef5300395dec6da74d1` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/47027821138 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2719963/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 4 Pauli-doily bridge challenges (QCB-001..QCB-004) in zero-Mathlib, zero-Classical.choice Lean 4.35.0 (31/31 audited declarations strictly in [propext, Quot.sound]): exact Gaussian-integer multi-qubit Pauli algebra; pure-kernel 10-grid 4-uniform cover proof of d=3 and 16x40=640 optima on W(3,2)=GQ(2,2); complete 35-cut classification of the eight-qubit totally isotropic real PG(3,2) solid on Q+(15,2) (Omega_L=Omega_R, rank census {0:1, 2:18, 4:16}, 8-edge slot-pair parity law, and all 32 projected 4-qubit linear doilies with d=3, 640 optima, and negative-line histogram {3:3, 5:16, 7:13}); and exact DIMACS, Born wrong-parity-zero, QGT Cauchy-Schwarz, and Bell-test bounds. Cross-verified to identical FNV-1a digest 2d6e76ef4b00f0e0 across Safe Rust, ISO C11 (ASan/UBSan + 100k fuzz), Python/NumPy dense projectors, and live Clifford-diagonalized execution in pinned Tsotchke Moonlab WASM 1.2.1 (33 doilies = 495 signed contexts x 8 states = 3,960 circuits = 31,680 joint Born probabilities, max diff 1.11e-15, exact 0 wrong-parity mass).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 31/31 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native, lake build + leanchecker --fresh + leanchecker-paranoid --fresh + live Palomar tamper test)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 31 Lean 4.35.0 theorems (19 core + umbrella + 4 non-vacuity + 7 adversarial) are purely kernel-checked strictly in [propext, Quot.sound] with zero Classical.choice and zero external SAT/bitvector solvers; executable cross-checks run on classical CPU hardware using pinned Moonlab WASM 1.2.1 (cd3b2347) and QGTL C kernels (no physical quantum processor or hardware advantage claimed); empirical copper nitrate nQFI=2.299+/-0.491 uses the SHA-256-pinned processed dataset of Scheie et al. (arXiv:2409.15249). Not externally peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-doily-bridge && (cd lean && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && pytest -v tests/test_bridge.py
```
