# Evidence & Falsification Dossier — `0TH-2026-031`

**Title:** Machine-Checked Pauli-Doily Contextuality, Universal Multi-Qubit Doily Cohomology, All-n Real-Solid Zero-Cone Factorization, and Multi-Engine Quantum-Simulator Verification  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Finite Geometry / Formal Verification / Quantum Simulation  
**Version / Date:** `v2.0.0` (2026-12-06)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-doily-bridge |
| Pinned Git Submodule | `repos/pauli-doily-bridge` @ `dd2e061196356987b10633641063d1a147fc139a` |
| GitHub Release | https://github.com/0thernes/pauli-doily-bridge/releases/tag/v2.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-031_pauli-doily-bridge/Donahue_2026_pauli_doily_bridge.pdf` |
| Frozen PDF SHA-256 | `71cadd1e50909d9bdbd7d0a0c23f334956e8892bfd57b9379598f821ae5fb42c` |
| arXiv / Source Bundle SHA-256 | `4769fb015a652d0b3991e533f51cc7aaf3cfd69c82855e36fc0f53d68b3932a9` |
| CI Verification Run | https://github.com/0thernes/pauli-doily-bridge/actions/runs/47708138730 |
| Software Heritage SWHID | `swh:1:snp:c6b829b6e575414b3b3c6451e9222473eeb02213` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Closed all 7 Pauli-doily bridge challenges (QCB-001..QCB-007) in zero-Mathlib, zero-Classical.choice six-kernel Lean 4.35.0 (49/49 audited declarations strictly in [propext, Quot.sound], 31 Palomar Comparator targets): QCB-001..QCB-005 (exact Gaussian-integer multi-qubit Pauli algebra; W(3,2) d=3 & 640 optima; 35-cut 8-qubit solid rank census {0:1, 2:18, 4:16}; 12 hyperbolic Peres-Mermin grid vs 4 elliptic ovoid cuts, 0 cones; Saniga four-qubit Plates 1-3); QCB-006 (UniversalDoilies.lean: explicit GQ(2,2) coboundary inverse proving all-N universal linear & quadratic doily rigidity d=3, 640 optima, 3<=n-<=12, All-N Linear Parity Lock n- in {3,5,7,9,11}, quadratic-twist coboundary law & parity rupture incl. 5Q n-=10 and anti-doily n-=12, plus exhaustive 3Q [336 lin / 1,008 quad] and 4Q [91,392 lin / 1,370,880 quad] censuses proving the 4-qubit {10, 12} lacunary gap); and QCB-007 (UniversalRealSolids.lean: all-n universal real-solid factorization, All-n Zero-Cone Theorem, and constructive spread-optimal commuting measurement clique covers 5/9/9 on W(3,2), Plate 2 W(5,2), and Plate 1 Q+(7,2)). Cross-verified bit-identically across Safe Rust (3-OS), ISO C11 (ASan/UBSan + 100k fuzz + libFuzzer; digests 2d6e76ef4b00f0e0 & 6f9838ae5dbc90c6), Python/NumPy + naive oracle + 6/6 mutants, and pinned Tsotchke Moonlab WASM 1.2.1 guarded by a 6-probe WASM32 ABI canary across 33 linear doilies (31,680 probs), 3 Saniga plates (30,240 probs), all 10 doily classes incl. 5Q anti-doily (450 circuits, 3,600 probs, max diff 6.11e-16), and Algorithm 6.2 rank-r stabilizer diagonalizer (0-CNOT QWC fast path; STO-3G H2 E=-1.1373071604 Ha; 4-spin AF Heisenberg E0=-8.0 with honest negative-covariance QWC 32.0 < Bell 48.0). Sealed with DigiCert RFC 3161 .tsr, 3-cal Bitcoin .ots, SLSA attestation, zero-CDN 5-Lab Observatory (incl. Lab 5 frontier-doilies.html), 100.0% (71/71) Build Standard v1.2.0, fixed release.yml (run 47712668602), and 0-warning AMS-LaTeX PDF + clean-room arXiv tarball.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 49/49 audited declarations strictly within [propext, Quot.sound], zero Classical.choice, zero sorry, zero _native; all 31 Palomar Comparator targets QCB-001..QCB-007 replayed inside bubblewrap across lean, leanchecker-paranoid, lean4lean, nanoda, con-leche, con-ron + dual live sorry & custom-axiom tamper gates in CI run 47708138730 & tag CI 47712668539; Release v2.0.0)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 49 Lean 4.35.0 theorems (30 core + umbrella + encoding bridge + 6 non-vacuity + 10 adversarial + 1 sanity) are purely kernel-checked strictly in [propext, Quot.sound] with zero Classical.choice and zero external SAT/bitvector solvers across 6 independent kernels (CI run 47708138730); executable cross-checks run on classical CPU hardware using pinned Moonlab WASM 1.2.1 (cd3b2347) guarded by a 6-probe WASM32 struct-offset ABI canary (no physical quantum processor or hardware advantage claimed); Algorithm 6.2 honestly reports higher Bell-clique Neyman variance (48.0 vs QWC 32.0) on the 4-spin AF Heisenberg singlet due to negative bond-to-bond covariance; empirical copper nitrate nQFI=2.299+/-0.491 uses the SHA-256-pinned dataset of Scheie et al. (arXiv:2409.15249). Not externally peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-doily-bridge && (cd lean && lake build && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution && lake env leanchecker-paranoid --fresh PalomarSolution) && (cd rust && cargo test --release) && (cd c && make test && make sanitize) && python3 reference/naive_oracle.py && python3 scripts/generate_fixture_v2.py && node scripts/replay_moonlab_wasm.mjs && node scripts/replay_saniga_plates_wasm.mjs && node scripts/replay_frontier_moonlab_wasm.mjs && pytest -v tests/test_bridge.py && python3 scripts/mutate.py && python3 scripts/stamp_timestamps.py --verify --negative-test
```
