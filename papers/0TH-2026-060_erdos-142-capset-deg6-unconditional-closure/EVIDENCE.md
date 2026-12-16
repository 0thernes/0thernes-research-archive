# Evidence & Falsification Dossier — `0TH-2026-060`

**Title:** Unconditional All-Dimension Closure of the Degree-6 Lasserre Cap-Set Sandwich, Exponential Integrality Gap, and Pellegrino's Theorem  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Semidefinite Programming / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-capset-deg6-unconditional-closure |
| Pinned Git Submodule | `repos/erdos-142-capset-deg6-unconditional-closure` @ `623a212bb146ff8b5e0284c12e366c2fc412c834` |
| GitHub Release | https://github.com/0thernes/erdos-142-capset-deg6-unconditional-closure/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-060_erdos-142-capset-deg6-unconditional-closure/main.pdf` |
| Frozen PDF SHA-256 | `dd9aac9fc07316f0d0c6feb6497b24802dc8d830f1bd07322d246fdc3fd3ba8e` |
| arXiv / Source Bundle SHA-256 | `6c5097d7a433a69bb255afba703d621b66b6f1dba713756432b93e3d1f0424f3` |
| CI Verification Run | https://github.com/0thernes/erdos-142-capset-deg6-unconditional-closure/actions/runs/49766068980 |
| Software Heritage SWHID | `swh:1:snp:07db9200306061e214238767ea6f5b2f0002cfd0` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unconditionally closes all 4 open items of Erratum E35 (Point 27) in zero-Mathlib Lean 4.35.0: single-predicate Degree-6 Shear-Fourier cap-set sandwich [1/6, 47/200 + 99/(200*3^(n-2))] for all n>=4 via 7 shifted Cholesky+DD certs, indicator soundness for FeasibleL3PlusF3, unconditional all-n Ellenberg-Gijswijt exponential integrality gap sharpened to n=16, 17 and all n>=19 (n=18 sharp boundary), and Pellegrino theorem alpha_3(F_3^3)=9.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 6 Palomar targets kernel-verified by 6 checkers (lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, Rust nanoda_bin: 5,939 decls) + dual zero-float Python verifiers (12 controls). Applies to Degree-6 Lasserre on F_3^n; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-capset-deg6-unconditional-closure && python3 verify.py --controls && python3 verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
