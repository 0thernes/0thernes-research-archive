# Evidence & Falsification Dossier — `0TH-2026-038`

**Title:** The Spectral-Tiling Obstruction Frontier: Sharp Finite-Group Thresholds, Functional Coven-Meyerowitz Rigidity at M*=144, Exact Farkas Duality, and a 20,264-Theorem Abelian Tiling Atlas  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Harmonic Analysis / Combinatorics / Additive Number Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/fuglede-spectral-tiling-frontier |
| Pinned Git Submodule | `repos/fuglede-spectral-tiling-frontier` @ `85d16ac6e61a5eac02488896ea0e0832367707b4` |
| GitHub Release | https://github.com/0thernes/fuglede-spectral-tiling-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-038_fuglede-spectral-tiling-frontier/Donahue_2026_fuglede_spectral_tiling_frontier.pdf` |
| Frozen PDF SHA-256 | `138591c92cf2d165315666e033daed3047411eccd7c51f26da1073dff481e1d9` |
| arXiv / Source Bundle SHA-256 | `d61573b55219d2a9df353719bec37c600459b751cad1c35da19bc872d0dd4f4d` |
| CI Verification Run | https://github.com/0thernes/fuglede-spectral-tiling-frontier/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726322/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Proves translational tiling divisibility, exact integer Farkas weak-tiling duality, an explicit rational positive-definite Galois-invariant functional tiling pair (f,g) on Z_144 satisfying strict (T1) on both factors while violating (T2) simultaneously (external exact MILP UNSAT for 1<=M<=143), cyclotomic Butson Hadamard spectral non-tiles BH(6,3) in Z_3^4 (with exact half-integral Lev-Matolcsi weak-tiling complement) and BH(6,4) in Z_4^4 x Z_2, minimal non-periodic Hajos factorizations at |G|=32 and Z_72, and 20,264 atomic theorems verifying exact Fuglede equivalence (7,008 = 7,008) across all 26 finite abelian groups of order 2<=|G|<=18.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 26 module files, 20,392 verified theorems strictly within [propext, Classical.choice, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 20,392 Lean 4.35.0 theorems are checked across 6 independent kernels; M<=143 UNSAT (MILP) and Z_3^3/Z_4^3/Z_4^4 UNSAT (SAT) are explicitly separated as external solvers; Eshkol AD, Moonlab/QGTL, and QRNG null benchmark (p_Holm=1.000) lie outside Lean. Continuous 1D Fuglede remains OPEN. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/fuglede-spectral-tiling-frontier && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
