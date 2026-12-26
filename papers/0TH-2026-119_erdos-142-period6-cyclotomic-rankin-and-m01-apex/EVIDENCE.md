# Evidence & Falsification Dossier — `0TH-2026-119`

**Title:** Sharp Period-Six Lagrange Exclusions, Multi-Degree Cyclotomic Peeling and Repeated-Root Rankin Bounds, and a Sub-1.635 Weighted-Sampling Certificate for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Number Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-period6-cyclotomic-rankin-and-m01-apex |
| Pinned Git Submodule | `repos/erdos-142-period6-cyclotomic-rankin-and-m01-apex` @ `856c39baf0f6f85c26814a6022593ddd54cd4870` |
| GitHub Release | https://github.com/0thernes/erdos-142-period6-cyclotomic-rankin-and-m01-apex/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-119_erdos-142-period6-cyclotomic-rankin-and-m01-apex/Donahue_2026_erdos-142-period6-cyclotomic-rankin-and-m01-apex.pdf` |
| Frozen PDF SHA-256 | `633ec143cec90a924b65234ee7436ea6a686c44a4177a1ba5dd2632fa41aa319` |
| arXiv / Source Bundle SHA-256 | `5b1a868bdf0e6dc65ec2e3f0b4b9555cd4eb545edfade9f5f33c230b4bf6ce38` |
| CI Verification Run | https://github.com/0thernes/erdos-142-period6-cyclotomic-rankin-and-m01-apex/actions/runs/51984878985 |
| Software Heritage SWHID | `swh:1:snp:4ed8412d509aa45d9ee937d3678e122c35a331ac` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Delivers three machine-verified improvements surrounding Erdos Problem #142: (1) Exact modulo-9 third-difference orbit surjectivity over all 1,458 aligned states and 18 exact three-point quadratic Lagrange certificates yielding degree-2 period-six measure records rho_2(62..64) = 8176/13455 (~0.607655, M=4/115) and rho_2(65..67) = 14446/23751 (~0.608227, M=85/2639), improving ZachL111/period-six-lifts (dfe780e9, 139/234 ~0.594017) by +0.013638 (>160x Lewis's margin over CampaignV67); (2) Universal Phi_2/Phi_3/Phi_4/Fejer telescoping peeling, universal cyclotomic integrality H(T)-H(1)=(T-1)Q(T) eliminating lcm(S) length barriers, exact periodic-pulse obstructions at D=4,8,16, and confluent-Vandermonde repeated-root lifting (K_rep), achieving 963/963 strict Rankin wins across k=62..1024 AND proved strict dominance for ALL k >= 1025 to infinity on BOTH Pure-Squarefree (SF: up to -11.29 at k=786, 105.648 vs 116.677 at k=1024, zero new lifting theory) and Repeated-Root (RP: up to -28.89 at k=848, 89.223 vs 116.677 at k=1024); (3) Exact zero-float 24,446-triangle closed-polygon weighted-sampling certificate at A = 1.635 (preserving 100% of Lewis recorded-products c0163026 analytic inequalities and GAP = 1/8000 verbatim, last_column n=0.184, t=0.95325, price excess 1/1000) pushing the conditional 3-AP exponent strictly past 11/40 = 0.275 to beta < 200/727 (~0.275103 > 1000/3637), paired with an unconditional Lean 4 proof of multi-term slope-allocation elimination. Zero-Mathlib Lean 4.36.0 Ubuntu CI #51984878985 GREEN, SWHID swh:1:snp:4ed8412d509aa45d9ee937d3678e122c35a331ac, 7-page AMS-LaTeX PDF.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, relaxedAutoImplicit = false, warningAsError = true, 65/65 audited declarations strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero admit, zero native_decide, Ubuntu CI #51984878985 SUCCESS passing lake build + independent leanchecker --fresh Wave9Apex & Solution + verbatim VerifyAxioms.lean README parity + AST zero-float zero-ast.Div Python oracle with 21 negative controls & live Lean sorry-tamper rejection + 31/31 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave9Apex.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Four explicitly separated tiers (CLAIMS.md): (1) Zero-Mathlib Lean 4.36.0 (65/65 declarations strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero native_decide, leanchecker --fresh PASS, Ubuntu CI #51984878985 SUCCESS) proves mod-9 1,458-orbit surjectivity, all 18 Lagrange cuts, universal Phi_2/Phi_3/Phi_4/Fejer peeling, universal cyclotomic integrality, D=4/8/16 periodic-pulse obstructions, repeated-root freq-1 nonnegativity, 22 landmark strict Rankin wins (k=62..1024), strict all-k >= 1025 asymptotic Rankin dominance, last_column + 6 column grids at A=1.635, and unconditional multi-term slope-allocation elimination; (2) Pure-stdlib AST-audited zero-float zero-ast.Div Python oracles verify all 88 SF (841 steps) & 275 RP (3,932 steps) chains for 963/963 + all-k>=1025 strict Rankin wins and all 6 M01 closed polygons (24,446 terminal triangles, max depth 24), rejecting 21 negative controls + live Lean sorry-tamper test; (3) Asymptotic 3-AP upper bound r_3(N) <= N exp(-c_beta (log N)^beta) for beta < 200/727 is CONDITIONAL on the five analytic weighted-sampling inequalities of Z. J. Lewis (recorded-products, Dec 2026), and RP Rankin asymptotic transfer uses the confluent-Vandermonde lift in paper/main.tex (SF uses only existing simple-root lifting); (4) Erdos Problem #142 remains strictly OPEN (0 / 2,000 grand problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-period6-cyclotomic-rankin-and-m01-apex && sha256sum -c CHECKSUMS.sha256 && lake build Wave9Apex Challenge Solution VerifyAxioms && lake env leanchecker --fresh Wave9Apex && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 -I -B scripts/verify_wave9_apex.py
```
