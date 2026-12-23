# Evidence & Falsification Dossier — `0TH-2026-083`

**Title:** Effective Quantitative 4-AP Bounds in F_5^n, Exact Bilinear Schur Norm, Zero-Fourier Spectral Positivity, Skewed-Pattern Degeneracy, and the Sharp (Z/4Z)^n Torsion Threshold in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-m03-f5-r4-effective |
| Pinned Git Submodule | `repos/erdos-142-m03-f5-r4-effective` @ `1a96242e3076355162e8c8a36a5cefbeb871a871` |
| GitHub Release | https://github.com/0thernes/erdos-142-m03-f5-r4-effective/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-083_erdos-142-m03-f5-r4-effective/Donahue_2026_erdos142_m03_f5_r4_effective.pdf` |
| Frozen PDF SHA-256 | `4069d028c6180f6c33200fa7dea0c882251bde281c03e4b03ab495313eaedfef` |
| arXiv / Source Bundle SHA-256 | `586eca448556458915f9b8d232134809c9955b59961939279ce5b189bb667c19` |
| CI Verification Run | https://github.com/0thernes/erdos-142-m03-f5-r4-effective/actions/runs/51221361866 |
| Software Heritage SWHID | `swh:1:rev:1a96242e3076355162e8c8a36a5cefbeb871a871` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization suite (13 proof files, 12,504 lines, 581 theorems/lemmas, 42/42 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across M03Effective & Solution, CI #51221361866, AST-audited zero-float zero-ast.Div Python oracle 7/7 + live sorry tamper rejection, 8-page 0-warning AMS-LaTeX monograph) attacking Target M03 (4-APs and Gowers U^3 over F_5^n), Blindspot B18 (Trap 10), and Target M18 ((Z/4Z)^n 2-torsion): (1) Unconditional zero-Mathlib Gowers U^3(F_5^n) inverse theorem via exact Z[phi]/Z[zeta_5] arithmetic, BSG, 5-line Ruzsa-Freiman, exact Darboux decomposition, and 5-line symplectic twirl (u3_inverse_f5_unconditional) combined with Witt/Chevalley-Warning maximal isotropic subspaces (2m+1<=n) to yield unconditional effective quantitative sublinear r_4(F_5^n) = o(5^n) with closed-form threshold N_0(D) = (3D+8)*2^{J(D)+1}-3 (r4_F5_effective_sublinear); (2) Exact Bilinear Schur Operator Norm over F_5^n (|sum a(x)b(y) zeta_5^{x.My}|^2 <= 5^n |ker M| ||a||_2^2 ||b||_2^2, bilinear_schur_operator_norm_f5), quadric 3-implies-4 closure, rank-2 shear interpolation, single-vector grid factorization, orthogonality codimension barrier, and 0-axiom isotropic linearization ceiling; (3) Three-line zero-Fourier physical-space spectral positivity sum_{x in G} (g o g)(x)^j >= 0 for every finite abelian group G and every integer j >= 1 including odd j (spectral_positivity_all_groups_all_j), Leng-Milicevic U^{2,r} dyadic bridge, and B18 Trap-10 catch proving {0,1,2,4} is affinely equivalent to {0,1,2,3} in F_5^n (b18_trap10_f5_degeneracy, [propext, Quot.sound]) while strictly inequivalent in F_7 (|AffAut|=2 vs 3); (4) Sharp (Z/4Z)^n 4-AP threshold: exact fiber-disjointness characterization ([propext, Quot.sound]), universal upper bound r_4((Z/4Z)^n) <= 2^{2n-1}+2^{n-1}, exact attainment r_4 = 3, 10, 36 for n = 1, 2, 3, strict breakdown for ALL n >= 4 via Skew-Tournament Even-Weight Kernel Injection (2^n - 2 <= 2n => n <= 3), universal quadratic cap <= (n+1)^2+1 on half-density fibers for ALL n >= 1 via Biorthogonal Rank-1 Matrix Trace Injection, strict sub-half-density r_4((Z/4Z)^n) < 2^{2n-1} for ALL n >= 8, and an explicit 128-point 4-AP-free witness at n = 4 (128 <= r_4((Z/4Z)^4) <= 135, beating 36^{4/3} since 128^3 = 2,097,152 > 1,679,616 = 36^4) with supermultiplicative tower r_4((Z/4Z)^{4k}) >= 128^k.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 13 Lean proof files, 12,504 lines, 581 theorems/lemmas, 42/42 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across M03Effective & Solution)
- **Library Entry Point:** `M03Effective.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 13 proof files compile cleanly in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit=false, warningAsError=true, pass VerifyAxioms.lean (42/42 strictly in [propext, Classical.choice, Quot.sound]; isotropic_linearization_ceiling uses 0 axioms; b18_trap10_f5_degeneracy and z4_proper4APFree_iff_fiber_disjoint use strictly [propext, Quot.sound]) and independent Ubuntu leanchecker --fresh across M03Effective & Solution (CI #51221361866), and pass AST-audited zero-float zero-ast.Div Python cross-checks plus live sorry tamper rejection. Our effective r_4(F_5^n) bound is an explicit tower-type quantitative o(5^n) bound; Green-Tao (2012) r_4(F_5^n) << 5^n/n^c remains asymptotically sharper, and quasipolynomial r_4(F_5^n), integer r_4(N) beyond Green-Tao (2017), exact r_4((Z/4Z)^n) for n >= 4 (note Karam arXiv:2612.27199 proves asymptotic exponential decay over Z_4^n), and Erdos Problem #142 ($10K) remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-m03-f5-r4-effective && sha256sum --strict -c CHECKSUMS.sha256 && lake build M03Effective Solution VerifyAxioms && lake env leanchecker --fresh M03Effective && lake env leanchecker --fresh Solution && python3 scripts/verify_m03.py
```
