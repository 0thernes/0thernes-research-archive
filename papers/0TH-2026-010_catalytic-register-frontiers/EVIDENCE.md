# Evidence & Falsification Dossier — `0TH-2026-010`

**Title:** Finite-Field Dichotomies, Sub-0.70 Four-Register Trotter Powering, Matrix Lifts, and Quantum Catalytic Unitaries in Passive Register Programs  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Computational Complexity / Algebraic Complexity / Formal Verification  
**Version / Date:** `v2.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; LIVE Palomar Registry high-trust PALOMAR-2026-11-26-000004 & Zenodo Concept DOI 10.5281/zenodo.24517198)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/catalytic-register-frontiers |
| Pinned Git Submodule | `repos/catalytic-register-frontiers` @ `db0b466851fced0349456fdc66bb83829d0ad7ae` |
| GitHub Release | https://github.com/0thernes/catalytic-register-frontiers/releases/tag/v2.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-010_catalytic-register-frontiers/Donahue_2026_catalytic_register_frontiers.pdf` |
| Frozen PDF SHA-256 | `3ae006c15cfeb6d2bf933feba8f10bf53769890d60b5b0ee0e8ea6b75dd95e6c` |
| arXiv / Source Bundle SHA-256 | `867b6f7992977676229372b64af29d6a3339a9202475cd35ccd015a900284810` |
| CI Verification Run | https://github.com/0thernes/catalytic-register-frontiers/actions/runs/51415844882 |
| Software Heritage SWHID | `swh:1:snp:823fd5f557ce76ea90d7ddf26891c52ae7060034` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24517198 |
| Palomar Registry | [`PALOMAR-2026-11-26-000004`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000004&version=2) |

## Core Result

Extends Vinciguerra (arXiv:2609.18692) with nine machine-checked theorem families (T1-T9, 38 theorems / 40 audited declarations): (T1-T4) prime-field digit-sum dichotomy with bi-directional formal-power-series soundness/completeness (T1sc/T1esc), strictly bilinear char-2 Frobenius collapse, 3-register Pascal-row loops (log_13 8 ~ 0.81071) and 4-register powering/product-ring moments, and balanced multilinear products; (T5, closes O3) complete Lucas-shadow characterization of passive 2-register programs over every finite field F_{p^e} with multiplicative-subgroup DFT collapse and zero-Mathlib GF9 witness; (T6, improves O2 below 0.70) universal all-(a,m) 1/m-Trotter bounce identity and pure-integer 4-register 6-access program prog4r_6call_x13 for x^13 (D_46 = 2^20*3^9*5^10, bad primes {2,3,5}), certifying log_13 6 ~ 0.69856 < 51/73 < 7/10 < log_19 8 < 17/24 < log_7 4 and 5-register powering in < 39*N^{log_13 6} accesses; (T7, promotes R3 to Tier-1) pure quadratic-shear Trotter 3-register family eliminating sporadic bad primes and machine-checked Vinciguerra Sec. 4.4 symmetrization lift symLift over Mat m R collapsing A^13 registers from Theta(m^12) to 3m^2 + C(m^2+1,2) = O(m^4) (Theta(m^8) collapse) plus O(m^6) sub-0.70 lift and all-N matrix powering via SubalgGen A; (T8) 3-register 3-access char-p program for x^{p^a+p^b} proving D^{pass}_{3,F_p}(3) = infty and x^3 in RP^{pass}_{F_2}(3,3), weight-k hypercubes, and machine-checked Ben-Or-Cleve (1992) 3-register NCRing products in 4^k ops; (T9) syntactic reversible bijections, zero-axiom quantum catalytic phase kickback and mixed-state catalytic invariance bridging to Buhrman et al. (TQC 2025, doi:10.4230/LIPIcs.TQC.2025.11), and F_2 Clifford-hierarchy separation + zero-ancilla C^{2^k-1}Z. Accompanied by exact-arithmetic exp1-exp5, 8/8 CaDiCaL 2.1.2 LRAT UNSAT certificates, 37/37 pytest, 62/62 Build Standard v1.2.0, 20-page 0-warning PDF, live Pages portal, DigiCert RFC 3161 TSA, OpenTimestamps, SWH snapshot, and Sigstore SLSA attestations.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 19 core modules = 14,160 lines + 23 standalone Palomar Comparator theorems [21 total .lean files, 15,597 lines], 38 exported theorems + prove_all + concrete 0 != 1 NonVacuity = 40 audited declarations; verified across all 6 distinct kernel implementations on Ubuntu CI run 51415844882 via lake check --paranoid: lean v4.35.0, leanchecker, leanchecker-paranoid, lean4lean, nanoda, con-leche [4,829 Solution / 61,886 full], con-ron [4,829 / 61,886], plus Windows CI; Sigstore Rekor logIndex 4569917166)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/Catalytic/NonVacuity.lean`

## Verification Boundary (Honest Epistemic Scope)

All 38 exported theorems (T1-T9), concrete 0 != 1 non-vacuity witnesses (ModP 2..17, Fin 3 -> ModP 13, GF4, GF9, non-commuting Mat 2 (ModP 7), pauliZChar, Int), and 23 standalone Palomar Comparator theorems are 100% machine-checked in zero-Mathlib Lean 4.35.0 (21 files, 15,597 lines, 0 warnings, strictly standard axioms; T3e and T9b use 0 axioms; T3f, T4, T6a, T6c, T8c, T9a use 0 Classical.choice) and verified on Ubuntu CI run 51415844882 across all 6 distinct Lean kernels (lean, leanchecker, leanchecker-paranoid, lean4lean, nanoda, con-leche 61,886 decls, con-ron 61,886 decls) + Windows CI. Exact arithmetic (exp1-exp5) and 8/8 LRAT UNSAT certificates are verified in Tier-2 Python/CaDiCaL; streaming bit-space accounting remains Tier-3 paper reduction; uniform D^{pass}_{3,Q}(t) = 2t-3 for t >= 10 (O1), r >= 4 upper bounds (O2 optimality), characteristic-0 r >= 3 lower bounds, Boyar-Find (O4), and quantum non-diagonal/active-output catalytic separations (O5) remain Tier-4 OPEN. Not peer reviewed; 0/1,900 grand Mega-Atlas problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/catalytic-register-frontiers && bash scripts/run_all.sh all
```
