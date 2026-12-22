# Evidence & Falsification Dossier — `0TH-2026-071`

**Title:** Erdos Problem #142 Sovereign Battlespace Campaign v60.0: New Certified Entry 4c and 31 Rankin Lower-Bound Records (k=8, 14..21, 27, 44..64), Unconditional All-Prime Meshulam-Roth and U^3(F_2^n) Engines, 25 Paley Primes, Erdos #160 M(4)=22, and MB5 Soundness in Zero-Mathlib Lean 4.36.0  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Game Theory  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v60 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v60` @ `382fd0301ceb55a334a4170b5c32a953f33cbcb2` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v60/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-071_erdos-142-battlespace-campaign-v60/main.pdf` |
| Frozen PDF SHA-256 | `de92339cffbf4b01d957b5649a8c8ffa385f4f8ea1bcb1ee8ec5ee98a27fde89` |
| arXiv / Source Bundle SHA-256 | `d968dd5bf4102616c88f2a68ea2eaeb76d698bb288c1e1fd81c3aaa2599169d0` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v60/actions/runs/51148776137 |
| Software Heritage SWHID | `swh:1:rev:382fd0301ceb55a334a4170b5c32a953f33cbcb2` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (8 core modules, 10 tracked Lean files, 4,801 lines, 126 public theorems, 57/57 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh CampaignV60 exit 0, two AST-audited zero-float Python oracles with 14 adversarial negative controls, live negative sorry tamper rejection, and a 7-page 0-warning AMS-LaTeX monograph) establishing: (1) Entry 4c Behrend constant record C_4c < 2.505331884317275 (C_nat < 2.085825612768751, mu = 580518528104847/10^15 on a 16,384-bin zero-float grid over pinned two_regime_profile.json, beating both Don2026-4c4 and ZachL111/tower-interpolation 2.505331884336507); (2) 31 brand-new higher-k Rankin lower-bound records (k=8 tightened symmetric quadratic lift gap > 1.5e-49 [>1.5e64x larger than Lewis], completing 4/4 M13; eight D4_M3 records k=14..21; k=27 octic 12/12 D8_MIXED duals + 22 minimal 10-point Lagrange witnesses giving rho_8=15571/1215000 and C_27 < 9.473681 < 9.489872; and all 21 remaining Tier-6 records k=44..64 completing 32/32 Tier-6 and 56/62 cumulative Rankin lengths); (3) unconditional all-odd-prime Meshulam-Roth over pure Z (forall p>=3 odd, n*R(n) <= 4*p^n without complex roots of unity) + M01 10000/37109 < 27/100 barrier; (4) unconditional U^3(F_2^n) Walsh/Parseval/derivative-Walsh peak/polar-quadratic phase engine + bent F_2^2 separation + 2D corners box-norm + Chang-Parseval + Bogolyubov 4A annihilator subspace; (5) unconditional all-dim composite-torsion law r_3((Z/2mZ)^n) = 2^n r_3((Z/mZ)^n) (forall m>=3 odd, n), pure-kernel certification of all 25 Paley-Sarkozy primes p==1(4) <= 257, c_2(Z/6Z)>=15, exact r_3((Z/4Z)^2)=6, r_4((Z/4Z)^2)=10, and pure-kernel Erdos #160 exact M(3)=12 and M(4)=22 (h(22)=4, h(23)=5); and (6) unconditional MB5 Erdos-Selfridge (Phi+top<32 => not Win) & double-threat fork soundness + non-vacuous sharp superlog_implies_erdos142.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `CampaignV60.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 8 core modules (126 public theorems; 57 crown declarations audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] with 0 sorry, 0 admit, 0 native_decide) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent Ubuntu lake env leanchecker --fresh CampaignV60 (exit 0), AST zero-float Python oracles (verify_4c_v60.py + verify_v60.py, 14 negative controls), live negative sorry tamper rejection, and Ubuntu CI run #51148776137. Entry 4c refines the pinned Don2026-4c4/Lewis two-regime base profile (full 16,384-bin DP verified in exact Python Fraction arithmetic, mu->C_4c atanh bracket proved in Lean kernel); Rankin ceilings compose newly certified stages with Lewis published companion stages and gamma. Erdos Problem #142 ($10K), integer r_3(N)/r_4(N)/r_k(N), Rankin asymptotic exponent 1/ceil(log_2 k), asymptotic Erdos #160, and asymptotic S1-S5 remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v60 && sha256sum --strict -c CHECKSUMS.sha256 && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh CampaignV60 && python3 -I -B scripts/verify_4c_v60.py && python3 -I -B scripts/verify_v60.py
```
