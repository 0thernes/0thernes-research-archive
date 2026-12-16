# Evidence & Falsification Dossier — `0TH-2026-053`

**Title:** All-beta in (1/12, 1/8] Planar Notched-Domain Midpoint-Potential Obstruction and Exponential Lebesgue-Outer-Measure Deletion Bounds  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Measure Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-planar-notch-obstruction |
| Pinned Git Submodule | `repos/erdos-142-planar-notch-obstruction` @ `b783596cd9369522b73761083893e9fa19351b8b` |
| GitHub Release | https://github.com/0thernes/erdos-142-planar-notch-obstruction/tree/b783596cd9369522b73761083893e9fa19351b8b |
| Frozen Archived PDF | `papers/0TH-2026-053_erdos-142-planar-notch-obstruction/Donahue_2026_planar_notch_obstruction.pdf` |
| Frozen PDF SHA-256 | `9659cfc08758c302a0dca4495b9b530f281c53153f5c40fb3f194a19c7352c3e` |
| arXiv / Source Bundle SHA-256 | `source-in-repo-paper-dir` |
| CI Verification Run | https://github.com/0thernes/erdos-142-planar-notch-obstruction/actions |
| Software Heritage SWHID | `swh:1:snp:dac7824be476c5582d1dbaa4040cd7d7050c3c52` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25241423 |

## Core Result

Proves full-domain midpoint-potential impossibility and quantitative exponential oscillation lower bounds K >= (2^chainLen(beta, eta) - 1)/36 across the ENTIRE continuous Elsholtz-Roth parameter regime beta in (1/12, 1/8] (including the endpoint beta = 1/8) for arbitrary unmeasurable deletions of 2D Lebesgue outer measure < eta^2/(2*1024^2), via an explicit finite dyadic grid obstruction and 2D Lebesgue translation pigeonhole bridge.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.37.0-rc1 + Mathlib (c47f9ad906c5) Palomar v0.4 formalization (13/13 .lean files with module headers, inspect_lean_sources 0 issues; 4 Palomar targets + 5 non-vacuity witnesses + 3 rejected Falsify negative controls; 0 sorry, 0 native_decide, strictly [propext, Classical.choice, Quot.sound]; exact Python verifier + GREEN GitHub Actions CI)
- **Library Entry Point:** `PalomarSolution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Obstructs bounded midpoint potentials on the Elsholtz-Roth planar notched domain R_beta for beta in (1/12, 1/8]; does NOT rule out other torus geometries or resolve the integer asymptotic in Erdos Problem #142 (which remains strictly OPEN). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-planar-notch-obstruction && lake build && lake env lean VerifyAxioms.lean && python3 -B scripts/verify_suite2.py
```
