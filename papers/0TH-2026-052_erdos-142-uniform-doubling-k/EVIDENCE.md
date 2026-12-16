# Evidence & Falsification Dossier — `0TH-2026-052`

**Title:** Sharp All-k Uniform Interval Doubling and Binary-Tree Cantor Packing for r_k(N)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Uniform Interval Doubling / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-uniform-doubling-k |
| Pinned Git Submodule | `repos/erdos-142-uniform-doubling-k` @ `bd1b3c74334eb97fa61ef7f187013c95d7c4ec5c` |
| GitHub Release | https://github.com/0thernes/erdos-142-uniform-doubling-k/tree/bd1b3c74334eb97fa61ef7f187013c95d7c4ec5c |
| Frozen Archived PDF | `papers/0TH-2026-052_erdos-142-uniform-doubling-k/Donahue_2026_all_k_uniform_doubling.pdf` |
| Frozen PDF SHA-256 | `e6d832f185d3fb90834acbdc7ed63ffad3f365457c4806b168611dc49cffbf21` |
| arXiv / Source Bundle SHA-256 | `source-in-repo-paper-dir` |
| CI Verification Run | https://github.com/0thernes/erdos-142-uniform-doubling-k/actions |
| Software Heritage SWHID | `swh:1:snp:39471a954d48990597ad9fc37df16690cb95633d` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25241426 |

## Core Result

Proves exact all-k, all-N binary-tree Cantor packing for r_k(N) with zero rounding loss, general multiplier M >= 2 doubling bounds matching the universal ceiling M - 1/ceil(k/M) to exact first order 2 - 2/k - O((log k)/k^2), uniform convergence inf_{N>=1} r_k(2N)/r_k(N) -> 2 as k -> infinity, and 7 sharp all-N rational improvements strictly exceeding 3/2 (k >= 6..16, plus k >= 20, 32, 64, 128).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Lean 4.35.0 Palomar v0.4 formalization (11/11 .lean files with module headers, inspect_lean_sources 0 issues; 6 Palomar targets + 4 Cantor corollaries + 5 non-vacuity witnesses + 3 rejected Falsify negative controls; 0 sorry, 0 native_decide, strictly [propext, Classical.choice, Quot.sound]; leanchecker + GREEN GitHub Actions CI)
- **Library Entry Point:** `PalomarSolution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Establishes uniform interval-doubling lower bounds and exact universal ceilings for r_k(M*N)/r_k(N); does NOT determine an asymptotic formula for r_k(N), and Erdos Problem #142 remains strictly OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-uniform-doubling-k && lake build && lake env lean VerifyAxioms.lean && python3 -B scripts/verify_suite1.py --check-lean
```
