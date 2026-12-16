# Evidence & Falsification Dossier — `0TH-2026-045`

**Title:** A Certified Multi-Tier Signed-Displacement Torus Tower for Behrend's Constant 4c  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Discrete Geometry / Exact Interval Certification / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-behrend-4c-multitier |
| Pinned Git Submodule | `repos/erdos-142-behrend-4c-multitier` @ `058898eaf14d939fa940fc19a2773548d3f8b75c` |
| GitHub Release | https://github.com/0thernes/erdos-142-behrend-4c-multitier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-045_erdos-142-behrend-4c-multitier/MultiTier4c_WorldRecord_Erdos142.pdf` |
| Frozen PDF SHA-256 | `1531c4c6216b010d162940f332d02570379c5549e8275f33f10b5e9b1f4bb5bf` |
| arXiv / Source Bundle SHA-256 | `18dacc9e0750fd2f27e5e782ddb2232d7be2f2cf8c35302e56225738c9594f2e` |
| CI Verification Run | https://github.com/0thernes/erdos-142-behrend-4c-multitier/actions/runs/49586455075 |
| Software Heritage SWHID | `swh:1:snp:37bcc4c33c2e69c2d0d55651b8aeabf642f1bcd6` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25226958 |

## Core Result

Formulates and machine-checks a K=16 multi-tier signed-displacement torus tower for Behrend's constant 4c, certifying all 272 discrete cuts and 272,033 exact rational cells without floating point to prove lambda >= 0.58051756, C_e < 2.08582882, and C_2 < 2.50533574 (strictly improving ZachL111's 2.50533581 at half the grid resolution N=16,000), while explicitly acknowledging Alex Gu's contemporaneous 14 Dec 2026 unformalized Python-checked row-state bound 2.505333822*.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib Palomar v0.4 formalization (9 Lean files, 22 VerifyAxioms declarations including Solution.solve_1..solve_5, 0 sorry, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; verified across 6/6 independent C++ and Rust kernels including nanoda_bin 4,528 decls plus 2/2 live tamper rejections, 272,033-cell zero-float exact rational verifier, and live Ubuntu GitHub Actions CI)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains strictly OPEN. This result improves the formalized zero-Mathlib Lean 4.35.0 certificate for the Behrend 4c tower constant to C_2 < 2.50533574 (lambda >= 0.58051756), while contemporaneous unformalized row-state work by Alex Gu (FireflySentinel, 14 Dec 2026, 2.505333822*) reaches a tighter numerical bound using an h-memory DP architecture. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-behrend-4c-multitier && lake build && lake env lean VerifyAxioms.lean && python verify_multitier_4c.py
```
