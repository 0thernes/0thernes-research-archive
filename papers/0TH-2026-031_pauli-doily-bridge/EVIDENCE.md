# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Eight-Qubit Solid Factorizations, Saniga Four-Qubit Plates, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v1.2.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `39ebf1e081e592752a7e91c8f2d984ce3efc4d28` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v1.2.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `70642981543595593fc73bd5fe7b64aae7694a399e860711fe45345a4c33fabb` |
| arXiv / Source Bundle SHA-256 | `8b0b7348aabaa3febdc5550386210af3f1bbc7999376b8fd0311e8f3471d8f31` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/47466866576 |
| Software Heritage SWHID | `swh:1:snp:4459c3b6c6d287a027e46b53ae631d9e1aae8f75` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 5 Pauli-doily bridge challenges (QCB-001..QCB-005) in zero-Mathlib, zero-Classical.choice six-kernel Lean 4.35.0 (38/38 audited declarations strictly in [propext, Quot.sound], 24 Palomar Comparator targets): exact Gaussian-integer multi-qubit Pauli algebra; pure-kernel 10-grid 4-uniform cover proof of d=3 and 16x40=640 optima on W(3,2)=GQ(2,2); complete 35-cut classification of the eight-qubit totally isotropic real PG(3,2) solid on Q+(15,2) (Omega_L=Omega_R, rank census {0:1, 2:18, 4:16}, 8-edge slot-pair parity law, all 32 projected 4Q doilies with d=3, 640 optima, neg-lines {3:3, 5:16, 7:13}); exact DIMACS, Born wrong-parity-zero, QGT Cauchy-Schwarz, & CHSH bounds; and QCB-005 pointwise q_4(u_L)=q_4(u_R) quadric-isometry dichotomy splitting the 16 rank-4 cuts into 12 hyperbolic Peres-Mermin grid cuts Q+(3,2) (incl. 1236|4578) vs. 4 elliptic ovoid cuts Q-(3,2) (incl. 1678|2345, 1235|4678), 0 cones, plus Metod Saniga's three four-qubit plates (Plate 1 PPIG 135-pt bijection, Plate 2 4Q Conwell heptad W(5,2) [63/315] + 35-pt/105-line Klein quadric Q+(5,2) + 5 dotted triangles, Plate 3 9-PPIG octad around YZYZ [71] with mult {0:35, 1:840, 2:420, 3:280}). Cross-verified to bit-identical FNV-1a digest 2d6e76ef4b00f0e0 across Safe Rust (3-OS), ISO C11 (ASan/UBSan + 100k fuzz + libFuzzer), Python/NumPy + Hypothesis + naive oracle + 6/6 mutants, and live pinned Tsotchke Moonlab WASM 1.2.1 across all 33 doilies (3,960 circuits, 31,680 probs, max diff 1.11e-15) AND all 3 Saniga four-qubit plates (1,890 distinct contexts, 3,780 circuits, 30,240 probs, max diff 9.99e-16; 61,920 total joint Born probabilities, exact 0 wrong-parity mass). Sealed with DigiCert RFC 3161 .tsr, 3-cal Bitcoin .ots, SLSA attestation, zero-CDN 4-Lab Observatory (incl. Lab 4 saniga-geometries.html), 100.0% (71/71) Build Standard v1.2.0, and 0-warning AMS-LaTeX PDF.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 38/38 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native; all 24 Palomar Comparator targets QCB-001..QCB-005 replayed inside bubblewrap across lean, leanchecker-paranoid, lean4lean, nanoda, con-leche, con-ron + dual live sorry & custom-axiom tamper gates)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 38 Lean 4.35.0 theorems (23 core + umbrella + encoding bridge + 5 non-vacuity + 8 adversarial) are purely kernel-checked strictly in [propext, Quot.sound] with zero Classical.choice and zero external SAT/bitvector solvers; executable cross-checks run on classical CPU hardware using pinned Moonlab WASM 1.2.1 (cd3b2347) and QGTL C kernels (no physical quantum processor or hardware advantage claimed); empirical copper nitrate nQFI=2.299+/-0.491 uses the SHA-256-pinned processed dataset of Scheie et al. (arXiv:2409.15249). Not externally peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-doily-bridge && (cd lean && lake build && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 reference/naive_oracle.py && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && node scripts/replay_saniga_plates_wasm.mjs && pytest -v tests/test_bridge.py && python3 scripts/mutate.py && python3 scripts/stamp_timestamps.py --verify --negative-test
```
