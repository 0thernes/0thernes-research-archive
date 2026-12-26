# Evidence & Falsification Dossier — `0TH-2026-063`

**Title:** Universal Quadratic 1/2-Span Linear Collapse, Octic Mod-16 Smith Normal Form Recurrences, and Shifted-Endpoint Period-3 Bounds for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Cyclotomic Filtering / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade |
| Pinned Git Submodule | `repos/erdos-142-wave4-spectral-unequal-cascade` @ `f585efef5d092ec9e0b96ac715c01312d896ec66` |
| GitHub Release | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-063_erdos-142-wave4-spectral-unequal-cascade/main.pdf` |
| Frozen PDF SHA-256 | `2c7b39503f5444cd810b513f518f738e00732dca4dea75766f702e470c3c6084` |
| arXiv / Source Bundle SHA-256 | `2abf268ce284bc76be629870340dfe86b4acf54faaf3bdfb5a3d61a61709539a` |
| CI Verification Run | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade/actions/runs/50723603818 |
| Software Heritage SWHID | `swh:1:snp:b77c7d5ddc391c03f7ce6fc47aeac4da2f8cd3a4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Establishes four zero-Mathlib Lean 4.35.0 modules and twelve fixed-comparison Rankin coefficient expressions for Erdos Problem #142: (1) quadratic 1/2-span integer reductions collapsing the r=16 threshold from 5+3(80-1)=242 to 32 positions with M=900; (2) Stage-1 period-4 and period-7 all-kill evaluations (rho_1(9)=23/30, rho_1(25..32)=2033/2352..129141/148960); (3) octic (D=8) mod-16 SNF congruence reductions across k=22..25; (4) shifted-endpoint period-3 certificates (10,935 residue pairs representing 295,245 completions) and all 50 nonzero period-5 phase masks in Python (worst-case ratio 1106273/29866850 > 1/63; 1/25 with 16 placements), yielding C_9 < 8.376154 and C_22..C_32 down to C_32 < 9.595394 (-52.02% vs O'Bryant 20.0), plus rational interval comparison 9.079610771988 < B < 9.079610771989 when substituting the Wave 4 octic input into Lewis's k=32 expression (9.098391753..9.098391754).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 6 Palomar targets (35 audited declarations) kernel-verified in Lean 4.35.0 (strictly [propext, Classical.choice, Quot.sound]) + supplementary lean/Comparison.lean + dual zero-float Python Fraction verifiers + check_peel.py (all 50 period-5 phase masks) + check_comparison.py + test_evidence.py + Ubuntu CI #50723603818 GREEN + SWHID swh:1:snp:b77c7d5ddc391c03f7ce6fc47aeac4da2f8cd3a4 (original v1.0.0 tag also audited across 6 checkers). Analytic Rankin digit-transfer and real-sequence reductions are proved on paper; pinned Lewis collection reports smaller coefficients at k=9 (8.362285) and k=32 (9.098392); lift-hypothesis compatibility for the 9.079611 expression remains open; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-wave4-spectral-unequal-cascade && python3 verify.py --controls && python3 verify_independent.py --controls && python3 check_peel.py && python3 check_comparison.py && python3 test_evidence.py && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
