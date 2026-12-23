# Evidence & Falsification Dossier — `0TH-2026-077`

**Title:** Erdos Problem #142 Battlespace Campaign v65.0: Complete 62/62 Higher-k Rankin Sweep (k=9..13 Paired Quartic Transfer & k=8 +78 OOM), Behrend 4c Record (< 2.505331884269847), Conditional-Columns LP (200000/742163), and 327 Core Additive-Combinatorics Theorems in Zero-Mathlib Lean 4.36.0  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v65 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v65` @ `67b940d126e6a5996c187634c2cc902e290dd00e` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v65/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-077_erdos-142-battlespace-campaign-v65/main.pdf` |
| Frozen PDF SHA-256 | `44f078a4101993a237f3905909c17cb16980f8ebae6663b662939d762fcb8783` |
| arXiv / Source Bundle SHA-256 | `91b63a0e6b4e91f3e0e3b4179242d15d2b66a079841d05882a585a1edf575d6a` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v65/actions/runs/51201978785 |
| Software Heritage SWHID | `swh:1:rev:67b940d126e6a5996c187634c2cc902e290dd00e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified 42-file zero-Mathlib Lean 4.36.0 sovereign suite (17,830 lines, 434 theorems/lemmas, 101/101 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], independent Ubuntu lake env leanchecker --fresh exit 0 across all 4 libraries CondCols/CampaignV65/Tower4c/Rankin60, 4 AST-audited zero-float Python oracles including SHA-256-pinned upstream Stage-2 4c replay + live sorry-tamper rejection, and 0-warning 7-page AMS-LaTeX monograph) establishing: (1) Complete 37/37 remaining higher-k Rankin sweep (k=8, k=9..13 closing the final 5 holdouts via M=16 common paired quartic transfer, k=14..21, k=26..27, k=44..64) completing 62/62 (100.0%) cumulative fleet coverage of k=3..64 over ZachL111, plus tightened k=8 curvature lift C_0 - C_8 > 10^{-35} (>10^{77}x / +78 OOM over Lewis and >137x sharper than Campaign v63); (2) New all-time Behrend 4c world record (RATE=12288, COUNT=16384, 32,768 exact integer bins, SCALE=10^24): mu = 362824080073/625000000000 = 0.5805185281168 => C_4c in (2.505331884269846, 2.505331884269847), beating ZachL111 (-6.67e-11), Campaign v61 (-4.29e-11), mrsoarer-rgb, and live Tao #1* [Don2026-4c4]; (3) Sharpest LP witness inside Zachary J. Lewis conditional-columns framework (82 scales, 83 labels, 4,228 low + 167 high knot inequalities): A = 342163/200000 = 1.710815, threshold 200000/742163 approx 0.269482580 > 10000/37109 (strictly conditional inside Lewis framework); (4) CampaignV65 core suite (327 public theorems, 12,167 lines): first pure-kernel proof of Goutam Pal (arXiv:2612.30629v1) 3-AP ILP binary optimality for all n >= 9 plus n=8 sharpness, unconditional Erdos-Selfridge Potential Theorem, all-layer Rankin ghost windows [3,16]/[3,64]/[3,4096], pure-kernel exact Erdos #160 h(22)=4, h(23)=5, h(35)<=5, exact saturation s_3(12)=4 & s_4(12)=7, 18 Paley primes p<=173, exact c_2(Z/6Z)=15, all-odd-prime AG(3,p) p^2-caps, all-m/odd-prime (Z/mpZ)^n exponential decay, 25 <= r_3(Heis_3(F_5)) <= 50, sharp U^3(F_2^n) phase-graph energy, Cameron-Erdos/Lee-Yang bounds, and universal primorial (Q-1)/Q divisor-cover.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 42 .lean files, 17,830 lines, 434 theorems/lemmas, 101/101 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across CondCols/CampaignV65/Tower4c/Rankin60)
- **Library Entry Point:** `VerifyAxioms.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 42 Lean files (434 theorems/lemmas, 101 crown declarations) compile in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit = false, warningAsError = true, pass VerifyAxioms.lean and independent Ubuntu leanchecker --fresh across all 4 libraries (CI #51201978785), and are cross-checked by 4 independent zero-float Python oracles. Continuum Behrend 4c, conditional-columns M01, and Rankin multi-stage frameworks credit Zachary J. Lewis (2026); Campaign v63 holds tighter m=8 constants at k=26..31 and Campaign v64 holds tighter Tier-6 constants at k=44..51, 62..64. Erdos Problem #142 ($10K), unconditional integer r_3(N)/r_4(N)/r_k(N), Rankin asymptotic exponent 1/ceil(log_2 k), and asymptotic S1-S5 remain strictly OPEN worldwide. Not externally peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v65 && sha256sum --strict -c CHECKSUMS.sha256 && python3 -I -B scripts/verify_v65.py --with-lean
```
