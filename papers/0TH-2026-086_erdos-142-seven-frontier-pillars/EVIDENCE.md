# Evidence & Falsification Dossier — `0TH-2026-086`

**Title:** Seven Formalized Frontier Pillars of Additive Combinatorics in Zero-Mathlib Lean 4: Kelley-Meka Sifting, Croot-Lev-Pach (Z/4Z)^n Decay, Zero-Real Regularity-Roth-Varnavides, Hanson-Petridis Paley Records, General Hales-Jewett & Van der Waerden, Vinh Incidence-Sum-Product, and Tier-8 / Infinite All-Tier Rankin Dominance  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-seven-frontier-pillars |
| Pinned Git Submodule | `repos/erdos-142-seven-frontier-pillars` @ `81ae74bbece99161bf899949c8552820649d8065` |
| GitHub Release | https://github.com/0thernes/erdos-142-seven-frontier-pillars/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-086_erdos-142-seven-frontier-pillars/Donahue_2026_erdos142_seven_frontier_pillars.pdf` |
| Frozen PDF SHA-256 | `d7ac04e1fa418f184123721cf1302d2f5b3db8c88c118e27c89581cf3977c29d` |
| arXiv / Source Bundle SHA-256 | `eff730647871c6bd02398b3ac3b930d4604dd6b5a200ea1988d096f2b7643f1e` |
| CI Verification Run | https://github.com/0thernes/erdos-142-seven-frontier-pillars/actions/runs/51268446719 |
| Software Heritage SWHID | `swh:1:rev:81ae74bbece99161bf899949c8552820649d8065` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (13 files, 12,594 lines, 1,375 decls / 391 theorems, 42/42 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh SevenPillars & Solution exit 0, AST-audited zero-float zero-ast.Div Python oracle 11/11 + live Lean 4.36.0 tamper rejection, 8-page 0-warning 0-overfull AMS-LaTeX monograph): (1) Kelley-Meka (2023) / Bloom-Sisask k-fold sifting engine on arbitrary finite abelian groups G (convolution-difference decoupling, sifted fiber extraction, and all-even-moment 3-AP unbalancing); (2) Croot-Lev-Pach (2017) exponential 3-AP decay on (Z/4Z)^n via F_2 polynomial rank and rational Chernoff (<= 3.611^n, explicit n=3 witness 54 < 64); (3) Zero-real Szemeredi weighted regularity -> Triangle Removal -> unconditional integer Roth r_3(N)=o(N) & Varnavides supersaturation; (4) Hanson-Petridis (2021) all-prime generalized Paley clique bound d|A|(|A|-1)<=p-1, sqrt(p/2) bound, p=3 mod 4 collapse, PLUS 3 new pure-kernel Paley-Sarkozy clique records alpha(P_449)=9, alpha(P_457)=11, alpha(P_461)=11 via GMP-bitmask BitCliqueCert + S_3 orbit reduction (0 native_decide, extending unbroken chain to 44 primes <= 461); (5) General all-m, all-r Hales-Jewett, general all-k, all-r Van der Waerden, Szemeredi-to-VdW bridge, and pure-kernel exact W(3,2)=9, W(4,2)=35, W(3,3)=27 via chunked bitmask trees (0 native_decide); (6) Spectral-free Vinh (2011) finite-field Szemeredi-Trotter incidence bound (p*I - |P||L|)^2 <= p|P||L|(p^2 - |P|) and Garaev-Vinh unconditional F_p sum-product theorem; (7) Pure-integer powering log-bracket certificates (zero floats, zero atanh, zero set_option) establishing first-ever Tier-8 (k=129..256, all 128 new lengths -> 254/254 Tiers 2-8, C_{129..255} < 51.816 [-42.75%], C_{256} < 47.515 [-47.50%] vs Rankin), Tier-8 D=64 (3^{32} scale) separating half-space, and unconditional infinite all-tier (forall n >= 6, all k >= 33 to infinity) Rankin dominance (>86.67x vs classical 1024).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 13 Lean files, 12,594 lines, 1,375 declarations / 391 theorems, 42/42 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh SevenPillars & Solution exit 0)
- **Library Entry Point:** `SevenPillars.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 13 Lean files compile in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, pass VerifyAxioms.lean (42/42 crown theorems strictly within [propext, Classical.choice, Quot.sound]) and Ubuntu leanchecker --fresh SevenPillars & Solution (CI #51268446719 SUCCESS, Save Code Now request 2794939 accepted), and pass AST-audited zero-float zero-ast.Div Python oracle (scripts/verify_seven_pillars.py, 11/11 gates + live Lean tamper test). Pillar 1 formalizes the combinatorial Kelley-Meka/BS sifting engine (full analytic Bohr-set exponent theta_3 = 1/12 remains separate); Pillars 2-6 formalize classical/known theorems plus 3 new pure-kernel Paley records (449, 457, 461) and exact W(3,2)/W(4,2)/W(3,3); Pillar 7 certifies Tier-8 & infinite all-tier Rankin constant dominance (retaining Rankin's exponent 1/ceil(log_2 k)). Erdos Problem #142 ($10,000), integer Behrend exponent 1/2, and Rankin exponent improvement for k>=4 remain OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-seven-frontier-pillars && sha256sum -c CHECKSUMS.sha256 && lake build SevenPillars Challenge Solution VerifyAxioms && lake env leanchecker --fresh SevenPillars && lake env leanchecker --fresh Solution && python3 scripts/verify_seven_pillars.py
```
