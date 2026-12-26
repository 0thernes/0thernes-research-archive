# Evidence & Falsification Dossier — `0TH-2026-112`

**Title:** Base-9 Period-Six Exclusion, Repeated-Root Confluent-Vandermonde Cyclotomic-Delta Lifting, and Breaking the Asymptotic Rankin-O'Bryant Constant Barrier  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-base9-cyclotomic-alltier-rankin-crowns |
| Pinned Git Submodule | `repos/erdos-142-base9-cyclotomic-alltier-rankin-crowns` @ `bde4db31f6a20b08964bae4d7d992367ae221398` |
| GitHub Release | https://github.com/0thernes/erdos-142-base9-cyclotomic-alltier-rankin-crowns/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-112_erdos-142-base9-cyclotomic-alltier-rankin-crowns/Donahue_2026_Base9_PeriodSix_RepeatedRoot_Cyclotomic_AllTier_Rankin_Crowns.pdf` |
| Frozen PDF SHA-256 | `03c0f8577a1e9d78707eac0a74d0e2cf1258fbeac3188fb228924a76e551ab59` |
| arXiv / Source Bundle SHA-256 | `01086901d2fa3221b1ff58a4f93709014066577914f7ff6a8c8c587d96db89b7` |
| CI Verification Run | https://github.com/0thernes/erdos-142-base9-cyclotomic-alltier-rankin-crowns/actions/runs/51946893405 |
| Software Heritage SWHID | `swh:1:snp:9eed51c62ef5681ed7fa6262a8df1360267b351b` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 + AMS-LaTeX monograph establishing four advances on Rankin-type progression-free lower bounds for Erdos Problem #142 (Ubuntu CI #51946893405 SUCCESS, leanchecker --fresh Solution PASS, DigiCert RFC 3161 TSA 0xACF63689, 0-warning Tectonic PDF + clean-room arXiv tarball): (1) Base-9 Period-Six Exclusion (D=2, 62 <= k <= 67): exact mod-108 jump recurrence forcing (b_0,...,b_48) mod 9 to be a bijection onto Z/9Z, general 3rd divided-difference 4-point quadratic non-alternation theorem (no midpoint equality needed), and exhaustive 1,458-triple verification lifting rho_2 from 139/234 to 211/351 (+5/702); (2) Repeated-Root Confluent-Vandermonde Cyclotomic-Delta Lifting (all D >= 1): proves [0, 1/L(F(z)(z-1)^(D+1))) is unconditionally degree-D admissible for k >= K_lift(D, F) for arbitrary cyclotomic multiplicities via explicit Bezout integer denominator M_0 = F(1)^(D+1) and frequency-1 squared-amplitude positivity C_1(t) = sum_j (P_j(t)^2 + sum_xi |Q_{xi,j}(t)|^2) >= 0 on R, with 73 curated milestones certified across D in {8,16,32,64,128,256}; (3) Breaking the 1961 Rankin / 2011 O'Bryant / 2026 Lewis asymptotic constant barrier C_k / (n * 2^((n-1)/2)) -> 1: exact sum-of-squares AM-GM bound <= (log_2 3)/2 < 0.792482 via Phi_2^{floor(D/3)}, and polynomial l1-submultiplicativity on Sudler G_33 (||G_33||_1 = 6572) proving limsup_{k->inf} C_k / (n * 2^((n-1)/2)) <= log_2(6572)/33 < 0.38431 (>61.56% asymptotic collapse); (4) Uniform all-k >= 62 strict dominance over ZachL111/period-six-lifts (dfe780e9) across all 963/963 lengths k = 62..1024 and all k >= 62, certifying C_62 < 14.757336, C_64 < 14.315650, C_128 < 24.120770, C_256 < 38.459935, C_512 < 59.566447, and C_1024 < 90.277853 (-22.63%).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 8 Lean files, 28/28 audited declarations strictly within [propext, Classical.choice, Quot.sound], Palomar Challenge/Solution spec, Ubuntu CI #51946893405 SUCCESS passing lake build + independent leanchecker --fresh Solution + VerifyAxioms parity + check_readme_axioms.py + AST zero-float zero-ast.Div Python oracle with 963/963 sweep, 10 negative controls & live Lean sorry-tamper test + 26/26 sha256sum --strict -c CHECKSUMS.sha256)
- **Library Entry Point:** `Base9CyclotomicRankin.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 8 Lean files build in zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 custom axioms; 28/28 VerifyAxioms.lean declarations strictly within [propext, Classical.choice, Quot.sound]) and pass independent lake env leanchecker --fresh Solution on Ubuntu CI #51946893405 plus AST zero-float zero-ast.Div Python oracle (963/963 exact rational interval sweep, 10/10 negative controls, live Lean sorry-tamper test) and 26/26 sha256sum --strict -c CHECKSUMS.sha256. Analytic bridge steps (Rankin composition theorem, confluent Vandermonde invertibility over C, Lagrange interpolation over R, boundary trimming) and imported baseline stage densities (Lewis periodic-lifts/tier-six-lifts, Donahue CampaignV67 rho_16 = 9781/49207500) are proved in paper/main.tex rather than formalized end-to-end in Lean/Mathlib. Power 1/ceil(log_2 k) of log_2 N is unchanged; Erdos Problem #142 ($10,000) remains open; doi: null; not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-base9-cyclotomic-alltier-rankin-crowns && sha256sum --strict -c CHECKSUMS.sha256 && lake build Base9CyclotomicRankin Challenge Solution VerifyAxioms && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_all_tier_rankin.py
```
