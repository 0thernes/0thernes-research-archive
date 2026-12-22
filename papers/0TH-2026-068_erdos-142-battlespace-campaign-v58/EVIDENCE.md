# Evidence & Falsification Dossier — `0TH-2026-068`

**Title:** Machine-Checked Additive Combinatorics, Higher-Order Gowers Uniformity, All-k Rankin Nested Spheres, and Exact Finite Extremal Certificates in Zero-Mathlib Lean 4.36.0 (Campaign v58.0)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Extremal Combinatorics  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v58 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v58` @ `0f76ebce623d68af118dd46e81b27072674807cb` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v58/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-068_erdos-142-battlespace-campaign-v58/main.pdf` |
| Frozen PDF SHA-256 | `fbce2bc8ee7b8fa6c4af2b37813dd84db89c21bc1aa088ce1aa8844c83972b97` |
| arXiv / Source Bundle SHA-256 | `e938a6ae945ddf31480e1752b023d9fef6ccd35fced156dda6f0a3bb9683ce0f` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v58/actions/runs/51080314608 |
| Software Heritage SWHID | `swh:1:rev:0f76ebce623d68af118dd46e81b27072674807cb` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (6 core modules, 8 Lean files, 13,049 lines, 385 public theorems, 68/68 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], independent leanchecker --fresh exit 0, 16 independent exact-arithmetic Python oracles, live negative sorry tamper rejection, and 0-warning 9-page AMS-LaTeX monograph) establishing: (1) AdditiveCore (Ruzsa triangle/covering, Petridis, Plunnecke-Ruzsa, unconditional quantitative BSG on finite abelian groups); (2) GowersComplete (all-s Gowers-Cauchy-Schwarz, all-k Generalized von Neumann, all-s degree-(s-1) polynomial-phase invariance, unconditional F_2^n U^2 inverse); (3) M01RothAndBarriers (exact Z[omega] Fourier analysis on F_3^n, unconditional Meshulam-Roth r_3(F_3^n) <= 2*3^n/n, Lewis scalar cost & exact 83/308 < 27/100 obstruction); (4) M03M04Deep (quadratic Gauss sum ||S(M)||^2 = 3^n |ker(M)|, pure-kernel exact r_4^proper((Z/6Z)^2) = 17, universal composite-torsion coset density cap, all-d/all-p diagonal tensor arank < prank, s-step nil-Bohr safe-interior vanishing); (5) B06RankinAllK (unconditional all-level m >= 1 Rankin nested-sphere (2^m+1)-AP-free theorem via discrete Leibniz, exact Newton interpolation, sum-of-squares degree doubling, carry-free base-B lifting, exact sphere pigeonhole, and 1/ceil(log_2 k) exponent lock); and (6) SingularitiesS1toS5 (all-d corners->AP + Chandra-Furst-Lipton NOF equivalence + pure-kernel exact c_2(Z/2..5Z) = {2,6,8,12} & c_3(Z/3Z) = 18; F_2^n PFR vs integer |A+A| >= 2|A|-1; all-degree PET Delta_h^d P = d! a_d h^d + unconditional infinite prime theorem p == 3 (mod 4) => r_sq(Z/pZ) = 1 + exact r_sq(Z/pZ) = {2,1,1,3} for p in {5,7,11,13}; U^2-vs-U^3 separation; cleared-integer dyadic reciprocal convergence).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `CampaignV58.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 6 core modules (385 public theorems; 68 headline theorems audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound]) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent lake env leanchecker --fresh CampaignV58 (exit 0), 16/16 exact-arithmetic Python oracles (zero floating point), AST-safe forbidden-token scan (0 violations), live negative sorry tamper rejection, and clean Ubuntu GitHub Actions CI run #51080314608. Erdos Problem #142 ($10K), integer r_3(N) vs Kelley-Meka/Bloom-Sisask, integer r_4(N) vs Green-Tao (2017), integer r_k(N) (k >= 5) vs Leng-Sah-Sawhney (2024), asymptotic breaking of Rankin's 1/ceil(log_2 k) exponent, and asymptotic Singularities S1-S5 remain explicitly OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v58 && sha256sum --strict -c CHECKSUMS.sha256 && python3 -I -B scripts/verify_v58.py
```
