# Evidence & Falsification Dossier — `0TH-2026-092`

**Title:** Anisotropic Norm-Form Varieties for Green's Problem 13, Non-Abelian Sharp K^4 Balog-Szemeredi-Gowers, Ruzsa QC_5 Polynomial-Sphere Obstructions, and Skewed/Off-Diagonal Progression Barriers in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions |
| Pinned Git Submodule | `repos/erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions` @ `266ada909e881142389eced0cf45a0b67ae81664` |
| GitHub Release | https://github.com/0thernes/erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-092_erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions/Donahue_2026_norm_varieties_schoen_bsg_and_qc5.pdf` |
| Frozen PDF SHA-256 | `7afa7dc616b927acc023d645d0481fee49b17d77b33cda5beb05a9075d7cdf75` |
| arXiv / Source Bundle SHA-256 | `af1a300ce88e3bedd87af4c59c513976b33033f9b687ea0aa9560c2b83fac39b` |
| CI Verification Run | https://github.com/0thernes/erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions/actions/runs/51309362931 |
| Software Heritage SWHID | `swh:1:snp:8afcf1b9d515c8a778aabe44769ec5b0f1858038` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (10 files [9 proof], 8,130 lines [7,951 proof], 223 theorems [202 proof], 67/67 audited VerifyAxioms decls / 21 Palomar targets strictly within [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & NormVarieties exit 0 in CI #51309362931, AST-audited zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, 12-page 0-warning 0-overfull AMS-LaTeX monograph) across four pillars: (1) Deterministic anisotropic cubic-norm hyperbolic varieties A_4 subset F_p^3 x F_p^{2m} for Green's Open Problem 13 proving exact |A_4| = p^m + p^3(p^m-1)p^{m-1}, exponential U^2-uniformity |G|E(A_4) <= |A_4|^4 + 8p^{7m+10}, simultaneous alpha^6 bounds across ALL 4-point linear patterns {0,s_1,s_2,s_3} (scaling to arbitrarily small alpha via direct products; exact p=5, m=2 oracle |A_4|=15,025, #4AP=378,625 < 5^8 = 25.8x below random), plus quartic-norm N_4 anisotropy for all primes p = 1 mod 4, 5-AP vanishing on M_3=N_4, exact all-prime permanent U^3 cofactor vanishing law 5p^3 - 6p^2 + 3p - 1 < p^6 (107/489/1,441 at p=3,5,7), and abstract all-k norm-variety vanishing; (2) First zero-Mathlib Lean 4 extension of BOTH Shao (2019) almost-all BSG and Schoen (2015) sharp K^4-BSG to ARBITRARY FINITE NON-ABELIAN GROUPS (8K|A'| > |A| and |A'(A')^{-1}| <= 2048 K^3|A| <= 16384 K^4|A'| under either K E_R(A) >= |A|^3 or K E_x(A) >= |A|^3), universal E_x(A) <= E_R(A) = E_L(A), and strict separation 44 = E_x(W) < E_R(W) = 48 on W subset S_3; (3) Universal all-degree PC_{2d+1} Euclidean-sphere polynomial-curve obstruction, literal Ruzsa (2005 Invent. Math. Appendix) QC_5-free Behrend set Lambda subset [0,(8M)^D) with (D(M-1)^2+1)|Lambda| >= M^D, and quadratic-pullback 5-AP barrier; (4) Complete 24-permutation prime classification of {0,1,2,4} (unique collapse at p=5), 11 pure-kernel (0 native_decide) exact cyclic extremals including strict separations r_{0,1,2,4}(Z/11Z)=4 < 6=r_4(Z/11Z) and r_{0,1,2,4}(Z/17Z)=7 < 8=r_4(Z/17Z) plus composite Z/8..12Z, universal skewed {0,a,b,c} U^3 Generalized von Neumann control, and constant-density off-diagonal 4-AP-avoiding quadruples on (Z/6Z)^n (density 1/2) and F_p^n (density >= floor(p/6)/p).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 10 Lean files [9 proof files], 8,130 lines [7,951 proof lines], 223 theorems [202 proof theorems], 67/67 audited VerifyAxioms declarations including 21 Palomar Challenge/Solution targets strictly within [propext, Classical.choice, Quot.sound] with 5 zero-Classical.choice and 1 zero-axiom theorems, Ubuntu lake env leanchecker --fresh Solution & NormVarieties exit 0)
- **Library Entry Point:** `NormVarieties.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 9 proof files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; Challenge.lean and Solution.lean match token-for-token across all 21 targets; VerifyAxioms.lean audits all 67/67 decls strictly within [propext, Classical.choice, Quot.sound] (5 zero-Classical.choice, 1 zero-axiom); Ubuntu CI #51309362931 passes lake build NormVarieties Solution, zero-drift VerifyAxioms diff, lake env leanchecker --fresh Solution & NormVarieties, and AST zero-float zero-ast.Div Python oracle with live Lean kernel rejection of 2+2=5; Software Heritage minted permanent snapshot swh:1:snp:8afcf1b9d515c8a778aabe44769ec5b0f1858038. Prior work credited explicitly: Green (100 Open Problems #13), Gowers (1998, 2001), Deng-Tidor-Zhao (2025), Schoen (2015), Shao (2019), Tao (2008), Behrend (1946), Bergelson-Host-Kra-Ruzsa (2005), and Gowers-Wolf (2010). Erdos Problem #142 ($10,000), optimal exponent of Green Problem #13, and 0/2,000 grand Mega-Atlas problems remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions && sha256sum -c CHECKSUMS.sha256 && lake build NormVarieties Solution && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && lake env leanchecker --fresh NormVarieties && python3 scripts/verify_norm_varieties.py --tamper-test
```
