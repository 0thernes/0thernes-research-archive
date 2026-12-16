# Evidence & Falsification Dossier — `0TH-2026-062`

**Title:** Repeated-Root Vandermonde-Cyclotomic Towers, First Tier-6 Lower Bounds (33 <= k <= 64), and Euclidean Spectral-Width Barriers for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Arithmetic Tensor Geometry / Formal Verification  
**Version / Date:** `v1.0.1` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers |
| Pinned Git Submodule | `repos/erdos-142-vandermonde-cyclotomic-and-atg-barriers` @ `7fce8965adde34505108741e610fa04467fd8c5d` |
| GitHub Release | https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-062_erdos-142-vandermonde-cyclotomic-and-atg-barriers/main.pdf` |
| Frozen PDF SHA-256 | `ec576d028116d799a8024c2046e44d2efebb7283f5e2184c03eeedc212f239b2` |
| arXiv / Source Bundle SHA-256 | `7af82c565f2960953df384e9eb7cd042c35259550925b0d68cbb7aa2665a20d5` |
| CI Verification Run | https://github.com/0thernes/erdos-142-vandermonde-cyclotomic-and-atg-barriers/actions/runs/49820059216 |
| Software Heritage SWHID | `swh:1:snp:b7143b4038668d12f8ec7805dcb781f1ce712ee4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Establishes 6 zero-Mathlib Lean 4.35.0 pillars for Erdos Problem #142: (1) repeated-root cyclotomic SOS lifting, pure (z+1)^{floor(D/3)} (sqrt(3))^{-D} barrier, and Vandermonde-Hadamard tower F_m(z) yielding an elementary explicit constructive proof of C_k = O(k^{2/5}(log k)^2); (2) one-polynomial non-unimodular peeling & higher-power slicing certifying rho_8 >= 1/34 (k >= 46), rho_8 >= 1/26 (k >= 49, 25 duals), and exact period-3 ceiling rho_16 >= 1/6561 (k >= 50) via 1 universal dual H_16(z); (3) first complete sharpened Tier-6 world-record table for all 32 lengths 33 <= k <= 64 (C_33 < 21.090997 down to C_64 < 16.139458, -52.45% vs O'Bryant 33.941125) plus 189,847 Delta^33 rays; (4) ATG Rankin-code Gaussian spectral width, Reed-Solomon duality, universal pairwise-distance/order-statistic identity, convex quad/pentagon laws, and exact k >= 4 Euclidean no-go wall; (5) universal quadratic k-AP telescope, two-phase detour, and noisy cap-set slice-rank rigidity; (6) [SAC] I(2,8) enclosure, two-leaf T/3 conservation, and constructive Weak Nullstellensatz certificate.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 6 Palomar targets (39 audited declarations; Tier-6 world records zero-axiom []) kernel-verified across 6 ABI-compatible checkers (lean, leanchecker --fresh, leanchecker-paranoid --fresh, con-leche, con-ron, Rust nanoda_bin: 2,382 decls) + live sorry-tamper rejection + dual zero-float Python Fraction verifiers (12/12 controls, 189,847 Delta^33 rays, 408 Rankin cuts, 77-monomial Nullstellensatz). Analytic Rankin transfer and asymptotic C_k = O(k^{2/5}(log k)^2) are proved in main.tex; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-vandermonde-cyclotomic-and-atg-barriers && python3 verify.py --controls && python3 verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
