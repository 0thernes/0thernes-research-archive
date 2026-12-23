# Evidence & Falsification Dossier — `0TH-2026-079`

**Title:** Machine-Checked Foundations Across the Five Grand Singularities on the Road to Erdos Problem #142: Corners, Integer PFR, Polynomial Szemeredi, Higher-Order Gowers Inverse Theory, and Exact Reciprocal & Shannon Capacity Bounds  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-five-singularities-s1-s5 |
| Pinned Git Submodule | `repos/erdos-142-five-singularities-s1-s5` @ `7420b882da97315f8b730f6404bce184768ec93a` |
| GitHub Release | https://github.com/0thernes/erdos-142-five-singularities-s1-s5/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-079_erdos-142-five-singularities-s1-s5/Donahue_2026_erdos142_five_singularities_s1_s5.pdf` |
| Frozen PDF SHA-256 | `f4db3d6f4a2361125642535595e9eca0d808e72c333e3c65436a0a3dfddf530e` |
| arXiv / Source Bundle SHA-256 | `b1b00b71959f0c9ed22b241f87a761592009ab9f7988d917da1a1f49dd7f82eb` |
| CI Verification Run | https://github.com/0thernes/erdos-142-five-singularities-s1-s5/actions/runs/51218143492 |
| Software Heritage SWHID | `swh:1:rev:7420b882da97315f8b730f6404bce184768ec93a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Sovereign zero-Mathlib Lean 4.36.0 suite (7 core modules, 8,051 proof lines, 260 theorems, 75/75 audited headline declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0, AST-audited zero-float Python oracle + live sorry/false tamper rejection, 0-warning 7-page AMS-LaTeX paper) spanning all Five Grand Singularities (S1-S5) on the road to Erdos Problem #142: (S1) exact pure-kernel c_2(Z/7Z)=22, c_2(F_2^3)=24, unconditional all-n>=3 8*c_2(F_2^n)<=3*4^n, all-prime c_{p-1}(F_p)=(p-1)p^{p-2}, NOF communication lower bound, and 3D witnesses c_3(F_2^1)>=6, c_3(F_2^2)>=48, c_3(Z/4Z)>=42; (S2) torsion-free Cauchy-Davenport & Freiman 2k-1 iff AP on Z, sub-2 doubling refutation, all-d GAP doubling, Ruzsa triangle inequality, additive-energy tensorization & Cauchy-Schwarz; (S3) exact pure-kernel cubic Sarkozy extremals for all 12 primes p<=103 (p=1 mod 3) and quartic extremals for all 8 primes p<=61 (p=1 mod 4), universal p-adic Ruzsa x^d lifts, Berend-Bilu rootless intersectivity for all primes, density-1/3 non-intersective y^2+1 refutation, and Bergelson PET well-founded termination; (S4) universal all-s Z[i] Gowers tensor multiplicativity, exponential classical U^3-vs-U^4 separation (11/32)^m, all-n char-2 quadratic integrability iff zero diagonal, non-classical Z[i] U^3/U^4 towers + classical correlation barrier <=10<16, and exact 3-step UT_4(Z) & 4-step UT_5(Z) nilpotency; (S5) exact QRat dyadic reciprocal convergence (<2K under 1/(log_2 N+1)^2 shell density) + dual harmonic divergence H_{2^r}>=1+r/2, all-p>=2 discrete Lp Behrend dM^2 curvature lock + AM-GM, Kelley-Meka theta_3=1/(a+b)<=1/2, universal r_k subadditivity & dyadic doubling-ratio telescoping, and three new pure-kernel D=8 odd-cycle Shannon capacity lower bounds: C_41 (Theta>=20.361390496068), C_45 (Theta>=22.356903648065), and C_49 (Theta>=24.374031816589).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 7 core modules + master/Solution/VerifyAxioms = 10 proof files, 8,051 lines, 260 theorems, 75/75 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution exit 0)
- **Library Entry Point:** `FiveSingularities.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 proof Lean files compile in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit=false, warningAsError=true, pass VerifyAxioms.lean (75/75 strictly within [propext, Classical.choice, Quot.sound]) and Ubuntu lake env leanchecker --fresh Solution (CI #51218143492), and are independently cross-checked by the AST-audited zero-float oracle scripts/verify_s1_s5.py with live negative tamper tests. All asymptotic bridges in GrandReductions.lean are explicitly tagged REDUCTION_ONLY. Erdos Problem #142 ($10,000), the asymptotic true density of integer r_3/r_4/r_k, asymptotic Singularities S1-S5, and exact asymptotic odd-cycle Shannon capacities Theta(C_n) (n>=7) remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-five-singularities-s1-s5 && sha256sum -c CHECKSUMS.sha256 && python3 scripts/verify_s1_s5.py --with-lean
```
