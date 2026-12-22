# Evidence & Falsification Dossier — `0TH-2026-070`

**Title:** Behrend C_4c < 2.505331884313, Thirty Rankin Lifts (32/32 Tier-6 Sweep & C_32 < 8.919107), Odd-Cycle Shannon Capacity Records (C_29, C_37), and Zero-Mathlib Lean 4.36.0 Extremal Verification (Campaign v61.0)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Information Theory  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v61 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v61` @ `8de3ba5f9e200a4d14cecd888e2f7d0af29c6542` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v61/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-070_erdos-142-battlespace-campaign-v61/main.pdf` |
| Frozen PDF SHA-256 | `0e38db6a98bf3615ca80aaf7915ed564a112ddc6f4d8c77bf6c730429c50adea` |
| arXiv / Source Bundle SHA-256 | `1f48e01085c58b948c7298e56a838b3d2a7d99e6233537f317b27dddf98cfb8f` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v61/actions/runs/51145604969 |
| Software Heritage SWHID | `swh:1:rev:8de3ba5f9e200a4d14cecd888e2f7d0af29c6542` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (7 modules, 9 Lean files, 2,798 lines, 79 public theorems, 49/49 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], independent Ubuntu CI lake env leanchecker --fresh CampaignV61 exit 0, exact zero-float Python oracle, live negative sorry tamper rejection, and 6-page 0-warning AMS-LaTeX monograph) establishing: (1) Behrend C_4c < 2.505331884313 (mu = 290259264053/500000000000 = 0.580518528106 via 16-subdivision 465-sample mesh and RATE=6144 16,384-bin zero-float DP certificate with 6/6 tamper rejections, reclaiming #1 over both [Don2026-4c4] 2.505331884734 and ZachL111/tower-interpolation 2.505331884336507); (2) 30 new/improved higher-k Rankin lower-bound records (k=14..21, breakthrough C_32 < 8.919107 via pure-kernel 4/7 m=4 2,048-word 112-dual lift raising rho_2(32) to 299/560, and k=44..64 + D=16 Phi_2*Delta^17 separating half-space theorem, completing a 32/32 clean sweep of Tier-6 k=33..64 alongside Campaign v59); (3) two new D=8 odd-cycle Shannon capacity world records Theta(C_29) >= 14.34627189 (1,794,371,897) and Theta(C_37) >= 18.36655742 (12,948,578,349) plus Theta(C_33) >= 16.37355390 (5,165,871,876); and (4) exact 2-torsion product law, all-n dihedral reduction, r_3(F_3^2)=4, r_3(A_4)=8, AG(3,7)/AG(3,11) elliptic paraboloid caps, exact 2D corners c_2(Z/3..5Z)={6,8,12}, Erdos #160 exact thresholds h(12)=3, h(13)=4, h(22)=4 (Lean) and h(23)=5 (37,775-node oracle), integer Cauchy-Schwarz/Jensen/moments, box-norm square non-negativity, entropic Ruzsa triangle inequality, all-degree PET drop, all-s Gowers cube flips, and 5 formal disproofs.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `CampaignV61.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 7 modules (79 public theorems; 49 crown declarations audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] with 0 sorry, 0 admit, 0 native_decide) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent Ubuntu lake env leanchecker --fresh CampaignV61 (exit 0), exact zero-float Python oracle verification (scripts/verify_v61.py), live negative sorry tamper rejection, and clean Ubuntu GitHub Actions CI run #51145604969. Behrend C_4c sharpens Zachary J. Lewis published two-regime baseline (SHA-256 pinned, not redistributed; full 16,384-bin DP verified in exact Python Fraction arithmetic, mu->C_4c conversion proved in Lean kernel); Rankin ceilings compose our sharpened stages with Lewis published companion stages and gamma. Erdos #142 ($10K), integer r_3(N)/r_4(N)/r_k(N), Rankin exponent 1/ceil(log_2 k), asymptotic Erdos #160 (Pokulevskii PALOMAR-2026-12-18-000083), and asymptotic S1-S5 remain OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v61 && sha256sum --strict -c CHECKSUMS.sha256 && lake build CampaignV61 && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh CampaignV61 && python3 -I -B scripts/verify_v61.py
```
