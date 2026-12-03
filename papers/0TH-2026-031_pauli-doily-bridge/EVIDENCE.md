# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Eight-Qubit Solid Factorizations, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v1.1.0` (2026-12-03)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `d0cb107e177cf0abe4f24f4512ba1234f9a0a001` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `158ab105e4f990bcef310d9167bdc06c1f6c6aba4412bb05112c56dbdb1b9de2` |
| arXiv / Source Bundle SHA-256 | `8d14e18ddfce5aa855c6beafadb84a17b409a81d7d9d36dd3b41d250da66fd43` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/47095183537 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2721228/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 4 Pauli-doily bridge challenges (QCB-001..QCB-004) in zero-Mathlib, zero-Classical.choice six-kernel Lean 4.35.0 (31/31 audited declarations strictly in [propext, Quot.sound]): exact Gaussian-integer multi-qubit Pauli algebra; pure-kernel 10-grid 4-uniform cover proof of d=3 and 16x40=640 optima on W(3,2)=GQ(2,2); complete 35-cut classification of the eight-qubit totally isotropic real PG(3,2) solid on Q+(15,2) (Omega_L=Omega_R, rank census {0:1, 2:18, 4:16}, 8-edge slot-pair parity law, product-sign factorization, and all 32 projected 4-qubit linear doilies with d=3, 640 optima, and negative-line histogram {3:3, 5:16, 7:13}); and exact DIMACS, Born wrong-parity-zero, QGT Cauchy-Schwarz, and Bell-test bounds. Cross-verified to bit-identical FNV-1a digest 2d6e76ef4b00f0e0 across Safe Rust (3-OS), ISO C11 (ASan/UBSan + 100k fuzz + libFuzzer), Python/NumPy dense projectors + Hypothesis, independent naive brute-force oracle, 6/6 genuine Python source mutants killed, and live Clifford-diagonalized execution in pinned Tsotchke Moonlab WASM 1.2.1 (33 doilies = 495 signed contexts x 8 states = 3,960 circuits = 31,680 joint Born probabilities, max diff 1.11e-15, exact 0 wrong-parity mass). Sealed with DigiCert RFC 3161 .tsr, 3-calendar Bitcoin .ots, SLSA attestation, and 100.0% Build Standard v1.2.0 compliance (14-page 0-warning AMS-LaTeX PDF).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 31/31 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native; all 20 Palomar Comparator targets replayed inside bubblewrap across lean, leanchecker-paranoid, lean4lean, nanoda, con-leche, con-ron + dual live sorry & custom-axiom tamper gates)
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
cd repos/pauli-doily-bridge && (cd lean && lake build && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 reference/naive_oracle.py && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && pytest -v tests/test_bridge.py && python3 scripts/mutate.py && python3 scripts/stamp_timestamps.py --verify --negative-test
```
