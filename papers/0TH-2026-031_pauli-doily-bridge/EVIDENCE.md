# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Universal Multi-Qubit Doily Cohomology, All-n Real-Solid Zero-Cone Factorization, Complete 960-Ovoid Q+(7,2) AG(2,3) Split Classification, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v2.1.0` (2026-12-07)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `d8dfdcffa7b5145e8eab3e3228b2534735ba3c9f` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v2.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `c7dd2fa15f3c2de5a680fa7c2cb7bce00a914df8a07ae69c8ca4682e0afe4fd6` |
| arXiv / Source Bundle SHA-256 | `19f399136ec78bd1f3a069229ca1a68c3ab45122dd536f74f2965bd7c3494cc1` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/47789227703 |
| Software Heritage SWHID | `swh:1:snp:07e380ceab5a589e0af9b3253bd8a02a4edcb2ea` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 8 Pauli-doily bridge challenges (QCB-001..QCB-008) in zero-Mathlib, zero-Classical.choice six-kernel Lean 4.35.0 (56/56 audited declarations strictly in [propext, Quot.sound], 35 Palomar Comparator targets): QCB-001..QCB-007 (exact Gaussian-integer multi-qubit Pauli algebra; W(3,2) d=3 & 640 optima; 35-cut 8-qubit solid rank census; Saniga Plates 1-3; UniversalDoilies.lean all-N linear & quadratic doily cohomology & 4Q 1,462,272-doily census proving {10, 12} lacunary gap; UniversalRealSolids.lean all-n zero-cone factorization & spread-optimal clique covers); and QCB-008 (OvoidSplitsAG23.lean, answering M. Saniga's 5 Dec 2026 problem & split plates: pole rigidity 6+6=12>10 forcing all 216 grid-product splits into AG(2,3) with 6 bold + 6 thin PM lines, O^+(8,2)-transitivity & 13 B_4-orbits proving Zero-Two Gap [760, 192, 0, 8] and 3:27:9:1 split taxonomy [216, 1944, 648, 72] incl. 72 T_3 Q^-(3,2) x 6-pt splits, all 8 triple-grid ovoids [O_4 = Saniga Dec 5 plates] with 4-line YYYY-pencil & two complementary 4-ovoid spreads [33 pts, 0 lines], and Cl_9 identity H_O^2 = 9 I_16). Four-way bit-exact verification across Lean 4, Safe Rust (3-OS), ISO C11 (-Werror, ASan/UBSan, 100k fuzz), Python/NumPy + naive oracle + 6/6 mutants, and pinned Tsotchke Moonlab WASM 1.2.1 (6-probe WASM32 ABI canary) yields identical digests 2d6e76ef4b00f0e0, 6f9838ae5dbc90c6, and 71b3bb10bddb0341; Moonlab WASM replays all 36 PM lines across Metod's 3 plates x 3 states (108 circuits, maxErr 2.22e-16) and exact 8-rotation Givens cascade (<H_O> = 3.0 > 2*sqrt(2) across all 3 balanced 2+2 splits) with honest analytical 1|3 biseparable boundary n_q0 = (-sqrt(3/7), 1/sqrt(7), sqrt(3/7)) on O_4. Sealed with DigiCert RFC 3161 .tsr, 3-cal Bitcoin .ots, SLSA attestation (Release run 47795326543), zero-CDN 6-Lab Observatory (incl. Lab 6 ovoid-splits.html), 100.0% (71/71) Build Standard v1.2.0, SWH swh:1:snp:07e380ceab5a589e0af9b3253bd8a02a4edcb2ea, and 0-warning AMS-LaTeX PDF + clean-room arXiv tarball.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 56/56 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native; all 35 Palomar Comparator targets QCB-001..QCB-008 replayed inside bubblewrap across lean, leanchecker-paranoid, lean4lean, nanoda, con-leche, con-ron + dual live sorry & custom-axiom tamper gates in CI run 47789227703 & tag CI 47795326459; Release v2.1.0)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 56 Lean 4.35.0 theorems (34 core + umbrella + encoding bridge + 7 non-vacuity + 12 adversarial + 1 sanity) are purely kernel-checked strictly in [propext, Quot.sound] with zero Classical.choice and zero external SAT/bitvector solvers across 6 independent kernels (CI run 47789227703 & tag CI 47795326459); executable cross-checks run on classical CPU hardware using pinned Moonlab WASM 1.2.1 (cd3b2347) guarded by a 6-probe WASM32 struct-offset ABI canary (no physical quantum processor or hardware advantage claimed); QCB-008 explicitly notes that H_O > 2*sqrt(2) witnesses simultaneous 2+2 entanglement rather than 1|3 GME (exact analytical 1|3 product eigenstate at n_q0 = (-sqrt(3/7), 1/sqrt(7), sqrt(3/7)) achieves <H_{O4}> = 3.0); Algorithm 6.2 honestly reports higher Bell-clique Neyman variance (48.0 vs QWC 32.0) on the 4-spin AF Heisenberg singlet; empirical copper nitrate nQFI=2.299+/-0.491 uses Scheie et al. (arXiv:2409.15249). Not externally peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-doily-bridge && (cd lean && lake build && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 reference/naive_oracle.py && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && node scripts/replay_saniga_plates_wasm.mjs && node scripts/replay_frontier_moonlab_wasm.mjs && node scripts/replay_ovoid_splits_moonlab_wasm.mjs && pytest -v tests/test_bridge.py && python3 scripts/mutate.py && python3 scripts/stamp_timestamps.py --verify --negative-test
```
