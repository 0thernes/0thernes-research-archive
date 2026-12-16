# Evidence & Falsification Dossier — `0TH-2026-044`

**Title:** Unconditional All-Order Lasserre / Sum-of-Squares Linear Barrier for Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Semidefinite Programming / Sum-of-Squares Hierarchy / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-all-order-lasserre |
| Pinned Git Submodule | `repos/erdos-142-all-order-lasserre` @ `dc6b31cf3b45dce5cefae65398892ece2d176769` |
| GitHub Release | https://github.com/0thernes/erdos-142-all-order-lasserre/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-044_erdos-142-all-order-lasserre/AllOrderLasserre_Erdos142.pdf` |
| Frozen PDF SHA-256 | `c99d35bcb87a3abf25fef06fc9ceba844608e62489579b4fd0244d705a45c8dd` |
| arXiv / Source Bundle SHA-256 | `20f3073c7bab4b708beaf08c3d2225795eab093a0554cfc200bc2df2119da2ff` |
| CI Verification Run | https://github.com/0thernes/erdos-142-all-order-lasserre/actions/runs/49582175672 |
| Software Heritage SWHID | `swh:1:snp:27c5a1b8eba28f50d688017fde02c1bbe056a311` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25226665 |

## Core Result

Proves unconditionally for every constant Lasserre/SoS order r >= 1 and every progression length k >= 3 that the order-r Lasserre relaxation with full localizing matrices admits a non-negative PSD moment functional attaining linear value >= c_{r,k} N on cyclic prime groups Z/pZ, integer intervals {1..N}, and F_3^n cap sets, with sharpened exact constants c_{1,3} >= 1/2, c_{2,3} >= 1/4, c_{3,3} >= 1/8, c_{4,3} >= 1/16, and c_{5,3} >= 1/32, ruling out sublinear constant-order Lasserre refutations for Erdos Problem #142.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib Palomar v0.4 formalization (15 Lean files, 16 VerifyAxioms declarations including Solution.solve_1..solve_5, 0 sorry, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; verified across 6/6 independent C++ and Rust kernels including nanoda_bin 7,738 decls plus 2/2 live tamper rejections and live Ubuntu GitHub Actions CI)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains strictly OPEN; this result is a structural barrier against constant-order Lasserre/SoS relaxations, not an upper or lower bound on r_k(N), and does not rule out super-constant order r = omega(1). Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-all-order-lasserre && lake build && lake env lean VerifyAxioms.lean && python verify_all_order_lasserre.py
```
