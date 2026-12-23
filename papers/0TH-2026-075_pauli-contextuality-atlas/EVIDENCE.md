# Evidence & Falsification Dossier — `0TH-2026-075`

**Title:** The Pauli Contextuality Atlas (v2.0.0): A 120-Item Cross-Domain Taxonomy, 8 Towers, 11 Bridges, 18 Zero-Mathlib Lean 4 Breakthroughs, Point-Deletion Tower, and 12 World-Record Bounds (N=7--12)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Contextuality / Finite Symplectic Geometry / Formal Verification  
**Version / Date:** `v2.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-atlas |
| Pinned Git Submodule | `repos/pauli-contextuality-atlas` @ `2136c7cceb955d7e95fd4e60b613a45d6d2311db` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-atlas/releases/tag/v2.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-075_pauli-contextuality-atlas/main.pdf` |
| Frozen PDF SHA-256 | `056d117e01504735e6d138d69aa14e0c2437a9eb1d11c5bed56febd36518a780` |
| arXiv / Source Bundle SHA-256 | `952694efe2fc41a15226308fc73ff7bf8e8b698913498fe154e7b0607412daff` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-atlas/actions/runs/51224702205 |
| Software Heritage SWHID | `swh:1:snp:6e6eeee46f1d0b3c54d6960c671edc2aa3184511` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified Pauli contextuality Atlas v2.0.0 (120 grounded findings across 10 classes x 12 items, 204 domain incidences, 77 multi-domain, 50 primary references, 12 audited correspondence threads resolving ISS-01/MAIL-10, 9 verified 0thernes quantum repos, 53-row N=2..12 ladder, 8 Escalation Towers, 11 Cross-Domain Bridges, 74x86 directed knowledge graph, zero-CDN WCAG 2.2 AA Observatory, 0-warning 6-page AMS-LaTeX monograph) paired with 18 zero-Mathlib Lean 4.35.0 theorems independently verified by Ubuntu leanchecker --fresh Solution (CI #51224702205): (1) Thms 1-9 (v1.0.0 retained): PRB-03 D_4-triality preservation of 960+960 Q+(7,2) spread splits ([propext]), PRB-01 D(45)-elimination & one-bit IIIY flip 1,365 -> 1,358 ([propext]), GAP-02 3 Type-A vs 7 Type-B Kramers-28 dichotomy & PRB-02 5Q Q-(9,2) Kramers-120 halving, and BRG-01 H^1 coboundary invariance & parity-circuit packing duality; (2) Thms 10-11: Proof of Metod Saniga's unpublished Two-Spread Conjecture for ALL N >= 2 linear and quadratic doilies (d(T_k) = 1 via rank-10 F_2 coboundary inverse) + universal Doily-Spread Negative-Line Parity Duality; (3) Thm 12 ([propext, Quot.sound]): Classical split Cayley hexagon H(2) in W(5,2) has rank 49/63 and exact degree 0 (witness 0xa0c8e669999ee), forcing exact degree 0 across all 23,814 solid-dot-dot lines (27,909 extended lines) of Saniga's 6Q polar-disjoint double-hexagon configuration (PRB-06); (4) Thm 13: Exact analytical closure of GAP-08 (2+2 separable ceiling 2*sqrt(2)) via a 3-term polar SOS polynomial identity with all-positive discriminant plus exact Z[sqrt(2)] sharpness witness attaining 128*sqrt(2); (5) Thms 14-15: Multi-qubit Point-Deletion Tower (N=2..5): d(W(3,2)\{p})=2, d(Q-(5,2)\{p})=8, d(Q+(5,2)\{p})=18, d(W(5,2)\{p})=60, d(Q+(7,2)\{p})=308, d(Q-(7,2)\{p})=306 (via external 61-orbit W(5,2) n<=93 census & 3,416 ellipsoid refutations), d(W(7,2)\{p})=1,554, d(Q+(9,2)\{p}) in [6,930, 6,932]; (6) Thms 16-18: 12 all-time zero-float exact-rational world-record lower bounds at N=7..10 (up to +10,255 on Q+(21,2) >= 172,066,802,805), N=10..12 trace-product upper bounds (W(19,2) <= 43,457,010,784 beating Wordson-Savith-Mahibha by 311,463,056; W(21,2) <= 708,102,473,824; W(23,2) <= 11,466,450,204,256), 1-line closure of WSM Open Problem 7, GAP-06 Levay-Saniga (3,5) pentagon real solid, GAP-07 2k-qubit k-doily stack (d=3k), and PRB-10 hypergram nonlocal-game / depolarizing visibility threshold bridge.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, autoImplicit = false, zero sorry, zero native_decide, zero maxRecDepth overrides, Ubuntu lake env leanchecker --fresh Solution exit 0 + live negative tamper rejection)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 18 exported theorems in lean/Solution.lean pass Lean 4.35.0 lake build (zero Mathlib, zero sorry, zero native_decide), VerifyAxioms.lean (strictly within [propext, Classical.choice, Quot.sound], with Thms 6 & 9 strictly [propext], Thm 1 strictly [Quot.sound], and Thms 4, 12 & 15 strictly [propext, Quot.sound]), Ubuntu leanchecker --fresh Solution (exit 0), live negative tamper gate, sha256sum --strict -c CHECKSUMS.sha256 (33/33), and all 7 exact Python solvers in CI #51224702205. The 12 high-dimensional world-record lower bounds (N=7..10) are certified in 100% zero-float fractions.Fraction / math.isqrt analytical-tail LP arithmetic in solvers/prove_highdim_mod32_lp_bounds.py (exact integer transfers verified inside Lean 4 Thm 16); the 61-orbit W(5,2) n<=93 ellipsoid check closing d(Q-(7,2)\{p})=306 and the 13 B_4^+-orbit census for PRB-03 are external to Lean (exact double-counting transfers and witnesses verified inside Lean 4). Remaining open frontier brackets: L_9Q(O) in [1,260, 1,358] (PRB-01), Q-(9,2) in [6,510, 7,087] (PRB-02), Q-(9,2) deletion triad (PRB-11), Q+(9,2)\{p} in [6,930, 6,932], and ambient non-hexagon lines of W(11,2) (PRB-06). Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-atlas && sha256sum --strict -c CHECKSUMS.sha256 && python3 solvers/verify_atlas_integrity.py && python3 solvers/prove_highdim_mod32_lp_bounds.py && cd lean && lake build PauliContextualityAtlas.SpreadSplitsBase && lake build PauliContextualityAtlas.SpreadSplitsLatin && lake build PauliContextualityAtlas.SpreadSplitsGreek && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution
```
