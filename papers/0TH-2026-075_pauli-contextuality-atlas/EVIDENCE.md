# Evidence & Falsification Dossier — `0TH-2026-075`

**Title:** The Pauli Contextuality Atlas (v3.0.0): A 120-Item Cross-Domain Taxonomy, 8 Towers, 14 Bridges, 24 Zero-Mathlib Lean 4 Breakthroughs, 18 Improved Lower Bounds (N=5--12), and Triple Infinite No-Go  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Contextuality / Finite Symplectic Geometry / Formal Verification  
**Version / Date:** `v3.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-atlas |
| Pinned Git Submodule | `repos/pauli-contextuality-atlas` @ `56f52f398d98a9421a564e5016ddb42aa3e6285e` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-atlas/releases/tag/v3.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-075_pauli-contextuality-atlas/main.pdf` |
| Frozen PDF SHA-256 | `8bb12e8a543b6ea84368ed9b84a79cf88a906569a9438e9a135d265e6a762814` |
| arXiv / Source Bundle SHA-256 | `351b507d7431f4f9e2d0647824b829c9f8814d307a83eadf6d7d56ce93990e58` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-atlas/actions/runs/51262048012 |
| Software Heritage SWHID | `swh:1:snp:9b13bfb15b74f778e550862db718e449309b516d` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified Pauli contextuality Atlas v3.0.0 (120 grounded findings across 10 classes x 12 items, 204 domain incidences, 77 multi-domain, 50 primary references, 12 audited correspondence threads, 9 verified 0thernes quantum repos, 61-row N=2..13 ladder, 8 Escalation Towers, 14 Cross-Domain Bridges, 83x104 directed knowledge graph, zero-CDN WCAG 2.2 AA Observatory, 0-warning 7-page AMS-LaTeX monograph) paired with 24 zero-Mathlib Lean 4.35.0 theorems independently verified by Ubuntu leanchecker --fresh Solution (CI #51262048012): (1) Thms 1-18 (v1.0.0-v2.0.0 retained): PRB-03 D_4-triality 960+960 spread taxonomy, PRB-01 D(45)-elimination & one-bit IIIY flip 1,358, GAP-02 Kramers-28 & PRB-02 Kramers-120, BRG-01 H^1 parity-circuit duality, Saniga Two-Spread Conjecture (d=1 all N>=2) & parity duality, PRB-06 6Q double-hexagon d=0 (27,909 lines), GAP-08 analytical 2*sqrt(2) SOS proof, Point-Deletion Tower N=2..5 (2,8,18,60,306,1554,[6930,6932]), N=7..10 improved bounds & N=10..12 upper bounds (W(19,2)<=43,457,010,784), WSM OP7, GAP-06/07, PRB-10; (2) Thms 19 & 24: Dual-proved N=5/6 lower bounds via BOTH zero-float mod-32 LP and exhaustive 4x135,623 finite-spectrum enumeration (Q-(9,2)>=6,512, W(9,2)>=28,839, Q+(11,2)>=121,124), N=12 bounds (Q-(23,2)>=2,838,356,828,440, W(23,2) in [11,361,750,940,823, 11,466,450,204,256], Q+(25,2)>=45,463,655,083,675; 18 improved bounds total), All-Even-N Mod-8 Obstruction, Mod-32 zero-shift Walsh law, and kernel-checked 4-orbit Fano / 30-coset reduction; (3) Thm 20: Universal cubic trace law Tr(M^3)=288(5355-2n_sec) & exact integer degree-4 minimal polynomial (M+3)(M-21)(M^2-18M-303)=0 giving conditional 7,000 floor on Q-(9,2), plus Cholesky-certified N=6 non-heredity spectral phase transition (V(Q-(11,2)|31,479)>=133,668>131,700 & V(W(11,2)|132,391)>=562,431>553,140); (4) Thms 21-22: Triple Infinite No-Go on Q+(2N-1,2) (no ovoids all N>=5 via pure F_2 linear independence |S|<=2N+1, no line-spreads odd N, no generator-spreads odd N>=3), bipartite W(7,2)\Q^+- elimination ([857,1260] & [1050,1100]), and exact 56-fold parabolic bridge Q+(9,2)\Q(8,2) <-> 240 x W(7,2)\Q-(7,2) ([3673,5400]); (5) Thm 23 (ZERO AXIOMS): Regular GF(2^10) 165-line spread S_165 splits uniformly into (45,120) with 0/120 Kramers-120 invariance across all 528/528 off-quadric poles, paired with exact 7,087 whiteboard partition, *a-g-a line, explicit 5-line all-violated quadratic doily spread (7,082), and lifted PRB-11 brackets [6511,7086], [6507,7082], [6347,6922] (regular [6347,7004]).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, autoImplicit = false, zero sorry, zero native_decide, zero maxRecDepth overrides, Ubuntu lake env leanchecker --fresh Solution exit 0 + live negative tamper rejection)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 24 exported theorems in lean/Solution.lean pass Lean 4.35.0 lake build (zero Mathlib, zero sorry, zero native_decide), VerifyAxioms.lean (strictly within [propext, Classical.choice, Quot.sound], with Thm 23 depending on zero axioms [], Thms 6 & 9 strictly [propext], Thm 1 strictly [Quot.sound], and Thms 4, 12, 15, 22 strictly [propext, Quot.sound]), Ubuntu leanchecker --fresh Solution (exit 0), live negative tamper gate, sha256sum --strict -c CHECKSUMS.sha256 (38/38), and all 10 exact Python solvers in CI #51262048012. The 18 improved lower bounds (N=5,7..10,12) are certified in 100% zero-float fractions.Fraction / math.isqrt arithmetic (and N=5 independently over all 4x135,623 reachable k-vectors); exact integer matrix verification of the Q-(9,2) degree-4 minimal polynomial and global Cholesky Frobenius bounds (<1e-11) for N=6 spectral phase transition run in exact Python (exact algebraic transfers, mod-8/mod-32 laws, Z[sqrt(6)] ceiling, and Fano/coset reductions verified inside Lean 4). Remaining open frontier brackets: L_9Q(O) in [1,260, 1,358] (PRB-01), Q-(9,2) in [6,512, 7,087] (PRB-02), Q+(9,2)\Q(8,2) in [3,673, 5,400] (PRB-04), Q-(9,2) deletion triad (PRB-11), Q+(9,2)\{p} in [6,930, 6,932] (PRB-12), and ambient non-hexagon lines of W(11,2) (PRB-06). Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-atlas && sha256sum --strict -c CHECKSUMS.sha256 && python3 solvers/verify_atlas_integrity.py && python3 solvers/prove_n5_exact_finite_and_spectral_obstructions.py && python3 solvers/prove_prb11_triad_and_prb04_bridges.py && python3 solvers/prove_highdim_mod32_lp_bounds.py && cd lean && lake build PauliContextualityAtlas.SpreadSplitsBase && lake build PauliContextualityAtlas.SpreadSplitsLatin && lake build PauliContextualityAtlas.SpreadSplitsGreek && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution
```
