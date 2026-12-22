# Evidence & Falsification Dossier — `0TH-2026-072`

**Title:** Erdos Problem #142 Battlespace Campaign v62.0: First-Ever k=26 D9 Octic Lift (16/16 Tier-5), 14 Tighter Tier-4/5 Records, Complete 32/32 Tier-6 Sweep, Behrend 4c, 15 Paley Primes (p<=257), Universal Exact 2D Corners c_2(Z/6Z)=15, and Unconditional All-N 3D Box-Norm, Croot-Sisask, Chang, U^4, and SOS6 Kernels in Zero-Mathlib Lean 4.36.0  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v62 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v62` @ `fb7fc12e58a89fba58bbd555427f44552eb534ba` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v62/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-072_erdos-142-battlespace-campaign-v62/main.pdf` |
| Frozen PDF SHA-256 | `034363513c3c310a72553e615b0199e8484a149f2ea3677be7cc8a463db00c3a` |
| arXiv / Source Bundle SHA-256 | `f78f37ec1046aab97fa7dddf216766b049192ec3a900fd868adee15925db848e` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v62/actions/runs/51152606734 |
| Software Heritage SWHID | `swh:1:rev:fb7fc12e58a89fba58bbd555427f44552eb534ba` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (7 core modules, 9 tracked Lean files, 3,967 lines, 145 declarations, 54/54 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], independent Ubuntu lake env leanchecker --fresh CampaignV62 exit 0, AST-audited zero-float Python oracle scripts/verify_v62.py with 0 float literals / 0 true-division ops + live negative sorry tamper rejection, and 0-warning 5-page AMS-LaTeX monograph) establishing: (1) First-ever k=26 true-sign D9 octic lift (12 exact D8_MIXED duals U_cap=81/5000 + 5+5 Lagrange witnesses + 27 exact D9 duals giving rho_8(26)=127/10125 > 1/81 and C_26 < 9.636037 < 9.643014), closing 16/16 (100%) of Tier 5 and lifting cumulative coverage to 57/62 lengths k=3..64 alongside Campaign v60 k=8 and Campaign v61 C_32 < 8.919107; (2) 14 strictly tighter Tier-4/5 world records over both Zach Lewis and Campaigns v60/v61 (k=14, 16..23, 27..31, e.g. C_14 < 6.000270, C_17 < 12.502313, C_27 < 9.472593 via rho_8=1561/121500) from 5 new D2_P5 lifts (3,125 words), 5 new D4_M3 lifts (6,561 words), and sharpened octic witnesses — all 19 consecutive C_14..C_32 certified inside Lean 4; (3) independent 65,536-bin Behrend 4c certificate (mu=5805185281049/10^13 => C_4c < 2.505331884318 < 2.505331884336507) and all 21 remaining Tier-6 records k=44..64 (32/32 Tier-6 sweep, pure-kernel k=62 324-word certificate); (4) universal pure-kernel exact 2D corners c_2(Z/6Z)=15 (explicit 15-point witness plus universal proof forall A, CornerFree2D 6 A -> card2D 6 A <= 15 via a proved-sound 1,997-node row-mask B&B search) plus c_2(Z/7Z)>=20, and universal exact Paley square-difference independence r_sq(Z/pZ)=alpha(P_p) for all 15 new primes p==1(4), 97<=p<=257; (5) unconditional all-N 3D box-norm Box^3 octic Cauchy-Schwarz control (S^8 <= N^18 * box3Norm N F), 3D corners to 4-AP bridge, all-n F_2^n Walsh/Parseval, Croot-Sisask L^{2m} spectral energy identity, Chang dissociated-set energy bound, U^3 derivative spectral identity & quadratic-phase invariance, cubic depolarization (Delta^3=6ah1h2h3, Delta^4=0), gowersU4F2_nonneg (U^4>=0), composite-torsion coset transfer (Z/9Z, Z/(4m)Z), 3-AP saturation (N<=|A|+3|A|^2), Cameron-Erdos sum-free families, and universal 3x3 SOS4 / 4x4 SOS6 PSD factorizations.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `CampaignV62.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 7 core modules (145 declarations; 54/54 crown theorems audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] with 0 sorry, 0 admit, 0 native_decide) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent Ubuntu lake env leanchecker --fresh CampaignV62 (exit 0), AST-audited zero-float Python oracle scripts/verify_v62.py --check-lean (+ live negative sorry tamper rejection), sha256sum -c CHECKSUMS.sha256, and Ubuntu CI run #51152606734. Behrend 4c refines the pinned Zach Lewis two-regime base profile (65,536-bin DP verified in exact Python Fraction arithmetic, mu->C_4c atanh bracket proved inside Lean 4 kernel); Rankin ceilings compose newly certified stages with Lewis published companion stages and gamma. Erdos Problem #142 ($10K), integer r_3(N)/r_4(N)/r_k(N), Rankin asymptotic exponent 1/ceil(log_2 k), Lewis k=9..13, asymptotic Erdos #160, and asymptotic S1-S5 remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v62 && sha256sum -c CHECKSUMS.sha256 && lake build CampaignV62 VerifyAxioms && lake env leanchecker --fresh CampaignV62 && python3 scripts/verify_v62.py --check-lean
```
