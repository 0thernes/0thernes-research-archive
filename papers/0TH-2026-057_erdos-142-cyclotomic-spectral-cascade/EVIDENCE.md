# Evidence & Falsification Dossier — `0TH-2026-057`

**Title:** The Cyclotomic L^1 Spectral Cascade for Rankin-Type Progression-Free Lower Bounds on Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-cyclotomic-spectral-cascade |
| Pinned Git Submodule | `repos/erdos-142-cyclotomic-spectral-cascade` @ `bcb9a94e41a972aa3aba7f9c9cd0e2f28fd3fd4f` |
| GitHub Release | https://github.com/0thernes/erdos-142-cyclotomic-spectral-cascade/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-057_erdos-142-cyclotomic-spectral-cascade/main.pdf` |
| Frozen PDF SHA-256 | `85d695cf22a333e4750a59fd0a02e0744ef819dc91697cb585c54081b8893c3e` |
| arXiv / Source Bundle SHA-256 | `0c3afd22fdf0620801da89355306c10939e3ce8aa09965ab20a681c73acfb053` |
| CI Verification Run | https://github.com/0thernes/erdos-142-cyclotomic-spectral-cascade/actions/runs/49749307823 |
| Software Heritage SWHID | `swh:1:snp:42f0ff876c6645c061a14cb857a3bedb36a12d73` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25276688 |

## Core Result

Introduces the Cyclotomic L^1 Spectral Cascade: (1) Universal Central-Binomial Period-2 Theorem proving L(D,{2}) = C(D+1, D/2) and rho_D = 1/C(D+1, D/2) ~ sqrt(pi*D/8)*2^{-D} for all even D=2m>=2, k>=3D+2; (2) Cyclotomic Unimodular Splitting (Res(Phi_p,Phi_q)=+-1) & 718 exact integer dual peeling certificates yielding rho_4=1/5 (k>=26, M=144), rho_8=1/81 (k>=26), rho_8=1/42 (k>=46); (3) 6 sharpened Tier-4 records k in {10,11,12,14,15,16} reaching C_16 < 5.469280 (-51.66% vs O'Bryant); (4) first complete sharpened Tier-5 table k=17..32 breaking 10.0 at C_32 < 9.837145 (-50.81% vs O'Bryant's 20.000).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Lean 4.35.0 (21/21 build jobs, 0 warnings, autoImplicit=false, 0 sorry in Solution/PalomarSolution, 0 native_decide, audited across 3 Lean checker modes [lean, leanchecker --fresh, leanchecker-paranoid --fresh] + 3 independent export checkers [con-leche, con-ron, Rust nanoda_bin (2,335 decls)] + live sorry tamper rejection; t6/exact cascade/dominance use 0 axioms [], t1/t5/universal theorem/all 23 bounds use [propext, Quot.sound], t2-t4 use [propext, Classical.choice, Quot.sound])
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Zero-Mathlib Lean 4.35.0 suite (autoImplicit=false, 0 sorry in Solution/PalomarSolution, 0 native_decide, standard Lean 4 axioms only, audited across 3 Lean checker modes + 3 export checkers con-leche/con-ron/Rust nanoda_bin + live tamper test) certifies the Universal Central-Binomial Theorem for all m:Nat, all 9 Bezout identities, all 718 peeling/MIXED_p6 duals, all 24 unequal-interval word tables, prop:thin for k=19..31, 1,330 Delta^17 rays at k=21, and all 23 rational atanh C_k bounds. Dual zero-shared-code pure-stdlib zero-float Python Fraction verifiers (12/12 controls rejected) additionally verify 1,914 D=2 period-exclusion orbits up to 11/24 and 129,095 Delta^17 rays (k=21,23,25,26). Analytic Rankin composition and Stage-1 linear inputs are proved in prose/literature. Unrefereed preprint; Erdos #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
python verify.py --controls && python verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
