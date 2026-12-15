# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Universal Multi-Qubit Doily Cohomology, All-n Real-Solid Zero-Cone Factorization, Complete 960-Ovoid Q+(7,2) AG(2,3) Split Classification, S_10 Decad Hyperbolic Nonad Barrier, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v2.2.0` (2026-12-14)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `fdb2b97820f9826aa66b0afec4f8cfe6ac0615de` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v2.2.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `9724e8c81e580e98c94aab55ea03580305bd4547237cb1a6e0b69bbe00515bb2` |
| arXiv / Source Bundle SHA-256 | `43015d4a8b33e37ca8c7e96a527d49ac64803c806794abbde1aea39b26e541df` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/49416979706 |
| Software Heritage SWHID | `swh:1:snp:eb18be67108e4aae8b482ea848b9a537a79b2a5d` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 9 Pauli-doily bridge challenges (QCB-001..QCB-009) in zero-Mathlib, zero-Classical.choice six-kernel Lean 4.35.0 (62/62 audited declarations strictly in [propext, Quot.sound], 39 Palomar Comparator targets): QCB-001..QCB-008 (exact Gaussian-integer multi-qubit Pauli algebra; W(3,2) d=3 & 640 optima; 35-cut 8-qubit solid rank census; Saniga Plates 1-3; UniversalDoilies.lean all-N linear & quadratic doily cohomology & 4Q 1,462,272-doily census proving {10, 12} lacunary gap; UniversalRealSolids.lean all-n zero-cone factorization & spread-optimal clique covers; OvoidSplitsAG23.lean complete 960-ovoid Q+(7,2) 2+2 split / AG(2,3) / Zero-Two Gap [760, 192, 0, 8] / Cl_9 identity H_O^2 = 9 I_16); and QCB-009 (NonadS10Decad.lean, responding to M. Saniga's 7 Dec 2026 email forwarding A. Muller's July 2024 Qontextium 1,365 nonad output: explicit S_10 Decad bijection & universal algebraic pairing omega_4(S,T) = |S cap T| mod 2, 4,725 = 1,575 + 3,150 nonad partition + 630 missing M-lines, 120 punctured elliptic quadrics E'_T forming a 24-uniform cover, 420 Peres-Mermin grids forcing v(E'_{1,2}) >= 53 and 10-section super-pigeonhole <= 89, exhaustive 2^12 = 4,096-state E_M bounds [27, 99], attaining witness nineQuadricsOptFn (238, 476, 882) / 1,358 / E'_{0,3,4} = 252 with exact 120-quadric histogram {252:1, 267:14, 270:42, 273:42, 276:21}, and algebraic GL(4,2) semi C_2 closed form + 136 = 1 + 30 + 105 pole partition + 9-orbit stabilizer decomposition proving the universal css_sign 1,365 barrier across all 130,560 four-qubit hyperbolic nonads). Four-way bit-exact verification across Lean 4, Safe Rust (3-OS, incl. brute-force 2,880-ovoid orbit cross-check), ISO C11 (-Werror, ASan/UBSan, 100k fuzz), Python/NumPy + naive oracle + 6/6 mutants, and pinned Tsotchke Moonlab WASM 1.2.1 (6-probe WASM32 ABI canary) yields identical digests 2d6e76ef4b00f0e0, 6f9838ae5dbc90c6, 71b3bb10bddb0341, and d5f1cc0e2ca7c449. Sealed with DigiCert RFC 3161 .tsr, 3-cal Bitcoin .ots, SLSA attestation (Release run 49416986592), zero-CDN 6-Lab Observatory, 100.0% (71/71) Build Standard v1.2.0, 18/18 live-verified citations (incl. Li-Gupta-Ganesh arXiv:2610.26465 & Bodor et al. arXiv:2612.12092), SWH swh:1:snp:eb18be67108e4aae8b482ea848b9a537a79b2a5d, and 25-page 0-warning AMS-LaTeX PDF + clean-room arXiv tarball.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 62/62 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native, zero set_option maxRecDepth; all 39 Palomar Comparator targets QCB-001..QCB-009 replayed inside bubblewrap across lean, leanchecker-paranoid, lean4lean, nanoda, con-leche, con-ron + dual live sorry & custom-axiom tamper gates in CI run 49416979706 & tag CI 49416986568; Release v2.2.0)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 62 Lean 4.35.0 theorems (38 core + umbrella + encoding bridge + 8 non-vacuity + 13 adversarial + 1 sanity) are purely kernel-checked strictly in [propext, Quot.sound] with zero Classical.choice, zero set_option maxRecDepth, and zero external SAT/bitvector solvers across 6 independent kernels (CI run 49416979706 & tag CI 49416986568); for QCB-009, the Lean kernel proves all combinatorial, 4,096-state E_M, 120-quadric histogram, witness 252/1,358, super-pigeonhole <= 89, and universal 130,560-nonad css_sign 1,365 barrier theorems directly, while the exact W(5,2) n<=89 branch-and-bound + zero-float exact-integer SDP discharge certifying d(E') = 252 and lifting the nonad bracket to [1,260, 1,358] lives in companion pauli-contextuality-lab v3.8.0 (and the exact nonad degree inside [1,260, 1,358] remains explicitly OPEN); executable cross-checks run on classical CPU hardware using pinned Moonlab WASM 1.2.1 (cd3b2347) guarded by a 6-probe WASM32 struct-offset ABI canary (no physical quantum processor or hardware advantage claimed); QCB-008 explicitly notes that H_O > 2*sqrt(2) witnesses simultaneous 2+2 entanglement rather than 1|3 GME (exact analytical 1|3 product eigenstate at n_q0 = (-sqrt(3/7), 1/sqrt(7), sqrt(3/7)) achieves <H_{O4}> = 3.0); Algorithm 6.2 honestly reports higher Bell-clique Neyman variance (48.0 vs QWC 32.0) on the 4-spin AF Heisenberg singlet; empirical copper nitrate nQFI=2.299+/-0.491 uses Scheie et al. (arXiv:2409.15249). Not externally peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-doily-bridge && (cd lean && lake build && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 reference/naive_oracle.py && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && node scripts/replay_saniga_plates_wasm.mjs && node scripts/replay_frontier_moonlab_wasm.mjs && node scripts/replay_ovoid_splits_moonlab_wasm.mjs && pytest -v tests/test_bridge.py && python3 scripts/mutate.py && python3 scripts/stamp_timestamps.py --verify --negative-test
```
