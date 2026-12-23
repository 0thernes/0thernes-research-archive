# Evidence & Falsification Dossier — `0TH-2026-010`

**Title:** Finite-Field & Characteristic-0 Dichotomies, Uniform All-t Separation, Sub-0.70 Four-Register Trotter Powering, Non-Commuting Matrix Lifts, and Quantum Catalytic Unitaries in Passive Register Programs  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Computational Complexity / Algebraic Complexity / Formal Verification  
**Version / Date:** `v3.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; LIVE Palomar Registry high-trust PALOMAR-2026-11-26-000004 & Zenodo Concept DOI 10.5281/zenodo.24517198)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/catalytic-register-frontiers |
| Pinned Git Submodule | `repos/catalytic-register-frontiers` @ `af3196d5b6ff14f4d14ee6a5f7e4cab8c619b456` |
| GitHub Release | https://github.com/0thernes/catalytic-register-frontiers/releases/tag/v3.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-010_catalytic-register-frontiers/Donahue_2026_catalytic_register_frontiers.pdf` |
| Frozen PDF SHA-256 | `9d483d3081f0cadbff9b53f8ec01ff5b93f1b5faab25fd14619c2ed71fce714f` |
| arXiv / Source Bundle SHA-256 | `db099b0bbd834427250642285e9c4c8df638835d0a1aa8722b9b76f71f6402c1` |
| CI Verification Run | https://github.com/0thernes/catalytic-register-frontiers/actions/runs/51440443166 |
| Software Heritage SWHID | `swh:1:snp:fc5cb93b41f99c63e35cf6ec7daaf331aca230f4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24517198 |
| Palomar Registry | [`PALOMAR-2026-11-26-000004`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000004&version=2) |

## Core Result

Extends Vinciguerra (arXiv:2609.18692) with thirteen machine-checked theorem families (T1-T13, 48 theorems / 50 audited declarations): (T1-T4) prime-field digit-sum dichotomy with bi-directional formal-power-series soundness/completeness (T1sc/T1esc), strictly bilinear char-2 Frobenius collapse, 3-register Pascal-row loops (log_13 8 ~ 0.81071) and 4-register powering/product-ring moments, and balanced multilinear products; (T5, closes O3) complete Lucas-shadow characterization of passive 2-register programs over every finite field F_{p^e} with multiplicative-subgroup DFT collapse and zero-Mathlib GF9 witness; (T6, closes O2 below 0.70) universal all-(a,m) 1/m-Trotter bounce identity and pure-integer 4-register 6-access program prog4r_6call_x13 for x^13 (D_46 = 2^20*3^9*5^10, bad primes {2,3,5}), certifying log_13 6 ~ 0.69856 < 51/73 < 7/10 < log_19 8 < 17/24 < log_7 4 and 5-register powering in < 39*N^{log_13 6} accesses; (T7, promotes R3 to Tier-1) pure quadratic-shear Trotter 3-register family eliminating sporadic bad primes and machine-checked Vinciguerra Sec. 4.4 symmetrization lift symLift over Mat m R collapsing A^13 registers from Theta(m^12) to 3m^2 + C(m^2+1,2) = O(m^4) plus O(m^6) sub-0.70 lift and commuting-subalgebra SubalgGen A powering; (T8) 3-register 3-access char-p program for x^{p^a+p^b} proving D^{pass}_{3,F_p}(3) = infty and x^3 in RP^{pass}_{F_2}(3,3), weight-k hypercubes, and machine-checked Ben-Or-Cleve (1992) 3-register NCRing products in 4^k ops; (T9) syntactic reversible bijections, zero-axiom quantum catalytic phase kickback and mixed-state catalytic invariance bridging to Buhrman et al. (TQC 2025, doi:10.4230/LIPIcs.TQC.2025.11), and F_2 Clifford-hierarchy separation + zero-ancilla C^{2^k-1}Z; (T10) exact characteristic-0 two-register dichotomy over arbitrary Char0Field K (incl. zero-Mathlib RatQ = Q) with bi-directional K-algebra FPS (FPS K) completeness (literal Vinciguerra Thm. 3.5); (T11, partially resolves O1) uniform infinite all-t three-register separation via Bombieri-Weyl harmonic-number apolarity proving x^t in RP^{pass}_K(3, t) for every Char0Field K and every t >= 5 (plus prog4_x5 D=54 at t=4), certifying D^{pass}_{3,K}(t) >= t > t-1 = D^{pass}_{2,K}(t) for all t >= 4; (T12) pure-integer 4-register 4-call x^7 with D = 486 = 2*3^5 valid over F_5 and F_7, universal simplex-centroid weighted-homogeneous degree ceiling D <= (r-1)(t-1) confining r=4 improvements to t <= 12, and complete pure-Nat Trotter optimality classification for all r >= 5, t >= 6 showing r in {3, 4} are the unique register counts improving on log_{2r-1} 4 along D(r,t) = (r-1)t - (2r-3); (T13, removes T7c commuting-catalyst restriction) general non-commutative Cook-Mertz finite-difference identity over any NCRing M with arbitrary non-commuting catalyst u, driving a literal 4-slot passive matrix machine (O, U, W, V) (3m^2 + C(m^2+1,2) = O(m^4) scalars) cleanly computing O <- O + A^N in 3*accesses < 104*8^ell = O(N^{log_13 8}) accesses for all m, N >= 1 and arbitrary non-commuting catalytic (O, U, W, V). Accompanied by exact-arithmetic exp1-exp6, 8/8 CaDiCaL 2.1.2 LRAT UNSAT certificates, 38/38 pytest, 62/62 Build Standard v1.2.0, 23-page 0-warning PDF, live Pages portal, DigiCert RFC 3161 TSA, OpenTimestamps, SWH snapshot, and Sigstore SLSA attestations.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 23 core modules = 21,893 lines + 28 standalone Palomar Comparator theorems [25 total .lean files, 23,619 lines], 48 exported theorems + prove_all + concrete 0 != 1 NonVacuity = 50 audited declarations; verified across all 6 distinct kernel implementations on Ubuntu CI run 51440443166 via lake check --paranoid: lean v4.35.0, leanchecker, leanchecker-paranoid, lean4lean, nanoda, con-leche [6,171 Solution / 63,311 full], con-ron [6,171 / 63,311], plus Windows CI; Sigstore Rekor logIndex 4571391691)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/Catalytic/NonVacuity.lean`

## Verification Boundary (Honest Epistemic Scope)

All 48 exported theorems (T1-T13), concrete 0 != 1 non-vacuity witnesses (RatQ, ModP 2..17, Fin 3 -> ModP 13, GF4, GF9, non-commuting Mat 2 (ModP 7) and Mat 2 (ModP 17), pauliZChar, Int), and 28 standalone Palomar Comparator theorems are 100% machine-checked in zero-Mathlib Lean 4.35.0 (25 files, 23,619 lines, 0 warnings, strictly standard axioms; T3e and T9b use 0 axioms; T3f, T4, T6a, T6c, T8c, T9a, T12b, T13a use 0 Classical.choice) and verified on Ubuntu CI run 51440443166 across all 6 distinct Lean kernels (lean, leanchecker, leanchecker-paranoid, lean4lean, nanoda, con-leche 63,311 decls, con-ron 63,311 decls) + Windows CI. Exact arithmetic (exp1-exp6) and 8/8 LRAT UNSAT certificates are verified in Tier-2 Python/CaDiCaL; streaming bit-space accounting remains Tier-3 paper reduction; uniform slope-2+ D^{pass}_{r,Q}(2m) >= (r-1)(2m-2)+1 (remaining part of O1), characteristic-0 upper bounds for r >= 3, Vinciguerra Sec. 6 Q1 (D^{pass}_{r,K}(4) > 2r-1), Boyar-Find (O4), and quantum non-diagonal/active-output catalytic separations (O5) remain Tier-4 OPEN. Not peer reviewed; 0/1,900 grand Mega-Atlas problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/catalytic-register-frontiers && bash scripts/run_all.sh all
```
