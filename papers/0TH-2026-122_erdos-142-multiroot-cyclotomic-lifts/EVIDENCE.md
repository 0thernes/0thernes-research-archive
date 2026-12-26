# Evidence & Falsification Dossier — `0TH-2026-122`

**Title:** Vandermonde-Fejer Exponent-5/12 Collapse of the Rankin-O'Bryant Constant, Multi-Root Quasipolynomial Cyclotomic Lifting, and Above-2/3 Stage-2 Binary-Ternary Trees up to U = 3/4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Number Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-multiroot-cyclotomic-lifts |
| Pinned Git Submodule | `repos/erdos-142-multiroot-cyclotomic-lifts` @ `08d909d967156d08211d39782c27f2e7af9019aa` |
| GitHub Release | https://github.com/0thernes/erdos-142-multiroot-cyclotomic-lifts/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-122_erdos-142-multiroot-cyclotomic-lifts/Donahue_2026_erdos-142-multiroot-cyclotomic-lifts.pdf` |
| Frozen PDF SHA-256 | `19c6f97d9a6415a01c9af4c833def03ca959f32ae105aa29765adadae08e0d33` |
| arXiv / Source Bundle SHA-256 | `bb2c64880b43d2caeacab22440ecb33593b28a5589b9f009f28f8b511342216b` |
| CI Verification Run | https://github.com/0thernes/erdos-142-multiroot-cyclotomic-lifts/actions/runs/51988535547 |
| Software Heritage SWHID | `swh:1:rev:08d909d967156d08211d39782c27f2e7af9019aa` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Delivers four zero-Mathlib Lean 4.36.0 and exact zero-float advances on Behrend-Rankin lower bounds for Erdos Problem #142: (1) Vandermonde-Fejer Exponent-5/12 Collapse: pairing multi-root quasipolynomial cyclotomic lifting with the exact determinant identity z^{C(N,3)} prod_{m=1}^{N-1} (z^m - 1)^{N-m} = det(z^{ab}) (||V_N||_1 <= N! by Leibniz expansion alone) and adaptive per-stage N_j = 2^{min(floor(j/2), floor((n-3-j)/4))} breaks not only the leading constant 1 of Rankin (1961) / O'Bryant (2011) but the exponent 1/2 itself, achieving C_k = O((log_2 k)^2 * k^{5/12}) = o(n * 2^{(n-1)/2}) (machine-checked adaptive_vandermonde_exponent_5_12, sumAbs_sumSignedMonomials_le, concrete V_6..V_16 with V_16 < 0.2778 beating Sudler G_33 0.38431, plus pure-algebraic all-m Laurent Hermitian SOS bounds 27^m and 97^m < 2/3 O'Bryant); (2) Multi-Root Quasipolynomial Cyclotomic Lifting & 38-Entry Borwein Ladder (D = 8..256): universal all-D, all-Phi Bezout integrality (M_0 = Phi(1)^{D+1}), open-interval annihilation, real-square dominance, Borwein D = 32 (L = 55,117 at K = 724), and {2,3,4,6} D = 64 (L = 188,295,611,026 at K = 775); (3) Above-2/3 Stage-2 Binary-Ternary Trees up to U = 3/4: proves quadratic carries stay ternary on [0, 3/4) and binary in Case C1 (tau >= 2U - 1) plus sound 4-index/8-index tau-elimination pruning, certifying 8 milestones from 19/30 (K = 104) to 3/4 (K = 338, +40.7% in log_2(1/rho_2) over 8/13); (4) Uniform All-k >= 62 Dominance & 963/963 Clean Sweep (k = 62..1024): strictly improves C_k over ZachL111/period-six-lifts at every integer k >= 62, lowering C_128 < 23.911360, C_256 < 36.736925 (-15.4%), C_512 < 55.753725 (-22.3%), and C_1024 < 85.621210 (-26.6%, -31.055+ units below 116.676845, and -4.65+ below 0TH-2026-112). Ubuntu CI #51988535547 GREEN, 7-page 0-warning AMS-LaTeX PDF.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 23/23 audited declarations strictly within [propext, Classical.choice, Quot.sound] [4 zero-axiom, 7 choice-free, 12 standard], zero sorry, zero admit, zero native_decide, Ubuntu CI #51988535547 SUCCESS passing lake build + VerifyAxioms strict allowlist + independent leanchecker --fresh Solution & VerifyAxioms + live Lean kernel tamper rejection + AST zero-float zero-ast.Div Python 3 oracle [all 7 suites + 12 negative controls] + 27/27 sha256sum --strict -c CHECKSUMS.sha256)
- **Library Entry Point:** `MultiRootLifts.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Explicitly separated scopes (CLAIMS.md, STATEMENT_FIDELITY.md, LIMITATIONS.md): (1) All discrete algebraic, polynomial-operator, universal Bezout integrality, all-m Laurent Hermitian SOS (27^m, 97^m), Leibniz signed-monomial L1, concrete V_6..V_16, universal all-n adaptive exponent-5/12 sum, 38 multi-root ladder, Stage-2 carry/pruning soundness, 54-case base-3 period-6, uniform all-k >= 62 dominance, 963-length sweep, and 24-row flagship interval theorems are machine-checked in standalone zero-Mathlib Lean 4.36.0 + leanchecker --fresh strictly within [propext, Classical.choice, Quot.sound]; (2) Full exhaustive Stage-2 tree verification for all 8 milestones (19/30 to 3/4), Vandermonde determinant polynomial identity (N = 3..7), and 12 adversarial negative controls are verified by the AST-audited zero-float Python 3 oracle; (3) Confluent-Vandermonde inversion, Lagrange no-wrap lift, classical determinant factorization for general N, and Rankin-Lewis composition to r_k(N) are human-readable proofs in paper/main.tex; (4) Erdos Problem #142 ($10,000) remains open worldwide and the exponent 1/n of log_2 N is unchanged; not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-multiroot-cyclotomic-lifts && sha256sum --strict -c CHECKSUMS.sha256 && lake build MultiRootLifts Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && lake env leanchecker --fresh VerifyAxioms && python3 scripts/verify_multiroot_lifts.py
```
