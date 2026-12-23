# Evidence & Falsification Dossier — `0TH-2026-075`

**Title:** The Pauli Contextuality Atlas (v4.0.0): Infinite All-Even-N Exponential Kramers Separation, All-N Doily Spectrum, Skew H(2) 24-Grid Dichotomy, Cubic-Kramers Complements, and 30 Zero-Mathlib Lean 4 Theorems  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Contextuality / Finite Symplectic Geometry / Formal Verification  
**Version / Date:** `v4.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-atlas |
| Pinned Git Submodule | `repos/pauli-contextuality-atlas` @ `ff10dc891d953d9d1ab62e4aeb7b4a810788fb16` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-atlas/releases/tag/v4.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-075_pauli-contextuality-atlas/main.pdf` |
| Frozen PDF SHA-256 | `88ba9e99e87dad26eab43c507421449ca73572140f65c7c39d7cab8ba1dc3ced` |
| arXiv / Source Bundle SHA-256 | `909aa35fda15b69b02f91e581f0983fe8a2edbe65f78e98176038eeab8fa34b4` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-atlas/actions/runs/51275134649 |
| Software Heritage SWHID | `swh:1:snp:0eb4b4619886763fbe40c76fceaac1a58545270d` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified Pauli contextuality Atlas v4.0.0 (120 grounded findings across 10 classes x 12 items, 204 domain incidences, 77 multi-domain, 50 primary references, 12 audited correspondence threads, 9 verified 0thernes quantum repos, 82-row N=2..21 ladder, 8 Escalation Towers, 17 Cross-Domain Bridges, 92x122 directed knowledge graph, zero-CDN WCAG 2.2 AA Observatory, 0-warning 7-page AMS-LaTeX monograph) paired with 30 zero-Mathlib Lean 4.35.0 theorems across 19 library modules independently verified by Ubuntu leanchecker --fresh Solution (CI #51275134649): (1) Thms 1-24 (v1.0.0-v3.0.0 retained): PRB-03 D_4-triality 960+960 spreads, PRB-01 D(45)-elimination & IIIY flip 1,358, GAP-02 Kramers-28 & PRB-02 Kramers-120, BRG-01 H^1 parity-circuit duality, Two-Spread d=1 all N>=2, 6Q double-hexagon d=0, GAP-08 2*sqrt(2) SOS, Point-Deletion Tower N=2..5, N=5..12 improved lower bounds, Q-(9,2) degree-4 MinPoly 7,000 floor & N=6 phase transition, PRB-04 triple infinite no-go & 56-fold bridge, and PRB-11 zero-axiom GF(2^10) 165-spread theorem; (2) Thm 25 (Infinite All-Even-N Exponential Kramers Separation): Proves universally for all m>=4 (N=2m>=8 to infinity, zero LP, zero floats) Mod-8 mode separation, discrete Markov floor E_S >= 3/256, and d(Q-(4m-1,2)) >= v_Kramers(2m) + 2^(3m-11) via 97,409 > 86,016, certifying 12 new lower bounds at N=14,16,18,20 (30 total across N=5..21 up to Q+(41,2) >= 201,094,394,292,209,208,001,050) plus the first two-sided 14-qubit bracket W(27,2) in [2,955,491,494,881,177, 2,964,401,629,465,856]; (3) Thms 26-27 (PRB-08 CLOSED All N>=2): Exhaustive 1,024-vector GQ(2,2) palindrome [3..12] forbids n^- in {0,1,2,13,14,15} for all N>=2; 256-map identity Phi(pi) = 2(Omega_2 xor Omega_4) (mod 4) proves strictly odd n^- in {3,5,7,9,11} for every linear doily in every dimension N>=2, with explicit [propext]-only Pauli realizations at N=4 (linear) and N=5 (quadratic); (4) Thm 28 (PRB-06 CLOSED): Sharp W(5,2) complement dichotomy d(W(5,2)\H_class(2))=0 vs. exact d(W(5,2)\H_skew(2))=24 (24 pairwise line-disjoint Mermin grids + witness 0x240c000a440050c8), and all three 6Q W(11,2) pairings attain exact degree 0 across all 35,847 commuting lines; (5) Thms 29-30 (PRB-12/04 & BRG-07/GAP-06): Universal Tr(A B^2) Kramers & tangent-cubic bounds lift W(7,2)\Q-(7,2) to >=1,184 (+327), Q+(9,2)\Q(8,2) to >=5,075 (+1,402), W(9,2)\Q-(9,2) to >=22,298, close exact d(Q+(7,2)\Q(6,2))=252 & d(W(5,2)\Q+(5,2))=42, and verify the [[7,1,3]] Steane (4,7) real-solid (63 pts, 651 lines, d=0, all 35/35 cuts q_L=q_R: 28 W(5,2) + 7 W(3,2), [propext] only).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, autoImplicit = false, zero sorry, zero native_decide, zero maxRecDepth overrides, Ubuntu lake env leanchecker --fresh Solution exit 0 + live negative tamper rejection)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 30 exported theorems in lean/Solution.lean pass Lean 4.35.0 lake build (zero Mathlib, zero sorry, zero native_decide), VerifyAxioms.lean (strictly within [propext, Classical.choice, Quot.sound], with Thm 23 depending on zero axioms [], Thms 6, 9, 27, 30 strictly [propext], Thm 1 strictly [Quot.sound], and Thms 4, 12, 15, 22 strictly [propext, Quot.sound]), Ubuntu leanchecker --fresh Solution (exit 0), live negative tamper gate, sha256sum --strict -c CHECKSUMS.sha256 (43/43), and all 11 exact Python solvers in CI #51275134649. Discrete Mod-8 separation, Markov floors, universal 97,409 > 86,016 exponential transfers, 1,024-vector doily cohomology, 256-map linear odd-parity, 24-grid skew hexagon lower bound, 3x35,847 6Q pairings, tangent-cubic algebraic inequalities, and 63-point Steane real-solid are checked inside Lean 4; standard Hermitian trace identities (Tr(A B^2), Tr(A^3), Kramers pairing, rank-2 Walsh compression) are proved analytically and checked in exact Python arithmetic. Remaining open frontier brackets: L_9Q(O) in [1,260, 1,358] (PRB-01), Q-(9,2) in [6,512, 7,087] (PRB-02), Q+(9,2)\Q(8,2) in [5,075, 5,400] (PRB-04), Q-(9,2) deletion triad (PRB-11), Q+(9,2)\{p} in [6,930, 6,932] (PRB-12), and W(7,2)\Q-(7,2) in [1,184, 1,260]. Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-atlas && sha256sum --strict -c CHECKSUMS.sha256 && python3 solvers/verify_atlas_integrity.py && python3 solvers/prove_v4_infinite_doily_skew_cubic_steane.py && python3 solvers/prove_n5_exact_finite_and_spectral_obstructions.py && python3 solvers/prove_prb11_triad_and_prb04_bridges.py && python3 solvers/prove_highdim_mod32_lp_bounds.py && cd lean && lake build PauliContextualityAtlas.SpreadSplitsBase && lake build PauliContextualityAtlas.SpreadSplitsLatin && lake build PauliContextualityAtlas.SpreadSplitsGreek && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution
```
