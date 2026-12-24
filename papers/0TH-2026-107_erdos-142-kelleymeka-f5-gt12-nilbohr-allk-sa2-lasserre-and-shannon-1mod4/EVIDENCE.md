# Evidence & Falsification Dossier — `0TH-2026-107`

**Title:** Kelley-Meka and Sanders Bogolyubov-Ruzsa over F_5^n, Green-Tao Quadratic Factors, Higher Gowers & Heisenberg Obstructions, Universal All-k SA(2)/Lasserre Separation, Unified 1 mod 4 Shannon Capacity, and Erdos Problem #160 in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-24)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4 |
| Pinned Git Submodule | `repos/erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4` @ `6cce9ab00295e10af274169f1ddad9408330c025` |
| GitHub Release | https://github.com/0thernes/erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-107_erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4/Donahue_2026_Wave8Apex_KelleyMeka_GT12_HigherGowers_SA2Lasserre_Shannon1Mod4_Erdos160.pdf` |
| Frozen PDF SHA-256 | `0722d8cd4660fdfab6f84e3b0b4e9852cc952819adcd346f3dc4a3aebc6d12af` |
| arXiv / Source Bundle SHA-256 | `499186748c19aa55d579e05c3ce422d9b90d991eb7667eacf66aa1a818c0871d` |
| CI Verification Run | https://github.com/0thernes/erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4/actions/runs/51496792929 |
| Software Heritage SWHID | `swh:1:snp:a3390a8dc4dc1527274d738be7e3e0b8c42accee` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar Wave-8 Apex Suite (11 Lean files, 20,586 lines, 537 proved theorems/lemmas [371 public], 91/91 audited declarations strictly within [propext, Classical.choice, Quot.sound], 15 Palomar Challenge/Solution targets, 12 paired non-vacuity & adversarial controls, Ubuntu CI #51496792929 SUCCESS, DigiCert RFC 3161 TSA e31a17b8, SWH swh:1:snp:a3390a8dc4dc1527274d738be7e3e0b8c42accee, 9-page 0-warning 0.00-pt Tectonic AMS-LaTeX monograph) spanning five zero-overlap pillars surrounding Erdos Problems #142 and #160 (R369-R373): (1) Kelley-Meka (2023) weighted & global spectral positivity, all-m binomial unbalancing, heavy correlation set size, Rademacher Khintchine & Marcinkiewicz-Zygmund symmetrization, Croot-Sisask L^(2m) almost-periodicity on arbitrary finite abelian groups, Chang's Spectral Theorem, Kelley-Meka spectral density increment, and Sanders (2012) quasipolynomial Bogolyubov-Ruzsa over F_5^n; (2) Green-Tao (2012) F_5^n quadratic Gauss-sum norm-squared & bias-rank law, rank regularization, quadratic-factor atom equidistribution, 4-AP counting, exact U^2/U^3 derivative-Fourier energy, Ruzsa-Freiman, popular-difference Sanders subspace extraction, and quadratic phase density increment; (3) Universal all-order Gowers monotonicity, all-degree Weyl differencing, polynomial-phase U^s = 1 over F_5^n, all-k Generalized von Neumann on finite abelian groups, infinite F_5^(2m) Heisenberg nilcharacter flat-Fourier U^3/U^2 separation, all-odd-prime Heis_3(F_p) graph laws (|A|=p^3, E_2=p^7+p^5-p^4, centered U^2, 3-AP/4-AP), and exact F_7 cubic-phase U^3/U^4 separation; (4) Universal all-k SA_2 upper bound & tight witness on k-APs, exact refutation identity (k-2)(k^2-k+1)-(k-1)^3 = -1 proving Lasserre_1 refutes SA_2 for all k >= 3, Lasserre degree-4 energy lower bound, pure-kernel cyclic r_5(Z/5..13Z), integer 5-AP shockwaves (N=9,14), and off-diagonal 5-AP overtake (Z/7Z and all N); (5) Unified ALL-(n = 1 mod 4, n >= 17) D=8 odd-cycle Shannon capacity closure strictly beating Hales across all four mod-16 classes (all_1mod4_d8_shannon_beats_hales), sharpened C_105 (M=465,465, 56,577,561,665,625), eight new consecutive records C_115..C_129 (294,929,514,414,144 / Theta >= 64.374634975943 at C_129), and Erdos Problem #160 (pair-packing lower bounds, exact r_4(4..14), exact jump h(4..12)=3 < 4=h(13), h(F_5^n) >= 4, and explicitly tagged REDUCTION_ONLY asymptotic bridge).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files, 20,586 lines, 537 proved theorems/lemmas [371 public], 91/91 audited declarations strictly within [propext, Classical.choice, Quot.sound], 15 Palomar Challenge/Solution specs, 12 paired positive/negative controls, Ubuntu CI #51496792929 SUCCESS passing lake build + independent leanchecker --fresh Wave8Apex & Solution + scripts/check_readme_axioms.py + AST zero-float Python oracle & live Lean negative tamper rejection + 36/36 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave8Apex.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 11 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 91/91 declarations strictly within [propext, Classical.choice, Quot.sound]; Ubuntu CI #51496792929 passes lake build, independent leanchecker --fresh Wave8Apex & Solution, scripts/check_readme_axioms.py, AST zero-float Python oracle scripts/verify_wave8_apex.py (+ live negative Lean 4.36.0 kernel tamper rejection), and 36/36 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA e31a17b8 and permanent Software Heritage snapshot swh:1:snp:a3390a8dc4dc1527274d738be7e3e0b8c42accee (Zenodo dry-run wired, doi: null, no external DOI minted). Scope boundaries: Erdos Problem #142 ($10,000), quasipolynomial r_4(N) over Z, quantitative inverse U^s(Z) theorems (s >= 4), higher-round SOS_r (r >= 2) tightness, exact Theta(C_n) for n >= 7, and optimal asymptotic Erdos #160 h(N) remain OPEN WORLDWIDE (0 / 2,000 grand Mega-Atlas problems retired). erdos160_asymptotic_bridge_reduction is explicitly tagged REDUCTION_ONLY. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4 && sha256sum -c CHECKSUMS.sha256 && lake build Wave8Apex Challenge Solution VerifyAxioms && lake env leanchecker --fresh Wave8Apex && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave8_apex.py
```
