# Evidence & Falsification Dossier — `0TH-2026-076`

**Title:** Machine-Checked Closures Across Eleven Structural Blindspots of Erdos Problem #142: Tier-7 Rankin Records (k = 65..128), Order 12-16 Non-Abelian Extremals, UT_4(Z) Nilpotency, Four-Level Gowers Hierarchy, Homometric F_13 4-AP Separation, and All-Prime AG(2,p) SOS Duals  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Higher-Order Fourier Analysis / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-eleven-blindspots |
| Pinned Git Submodule | `repos/erdos-142-eleven-blindspots` @ `eeb17d779e75be9c4c3d4d7823feea70e9c52983` |
| GitHub Release | https://github.com/0thernes/erdos-142-eleven-blindspots/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-076_erdos-142-eleven-blindspots/main.pdf` |
| Frozen PDF SHA-256 | `79f1d1a4f0da9b9888ccb17fda17065a45213cc6c7acd08e3ad629e5727a6abb` |
| arXiv / Source Bundle SHA-256 | `8be95d786b37bf8888c877fdfd31cecc362da9f9ea7906252bb14f70de692060` |
| CI Verification Run | https://github.com/0thernes/erdos-142-eleven-blindspots/actions/runs/51212470512 |
| Software Heritage SWHID | `swh:1:rev:eeb17d779e75be9c4c3d4d7823feea70e9c52983` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Standalone 16-file zero-Mathlib Lean 4.36.0 suite (5,098 lines, 136 theorems, 64/64 audited crown declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu leanchecker --fresh ElevenBlindspots & Solution exit 0 in CI #51212470512, AST-audited zero-float zero-ast.Div exact-rational Python oracle with live sorry tamper rejection, 7 kernel adversarial negative controls, 0-warning 8-page AMS-LaTeX white paper) directly attacking all eleven remaining partial blindspots (B01, B03, B04, B06, B16, B17, B18, B19, B20, B21, B23) of the Erdos #142 battlespace: (1) B06 FIRST pure-kernel Tier-7 (k=65..128) Rankin records across all 64 lengths via universal all-even-D Phi_2(E) Delta^{2m+1} (D=32 scale 3^16=43,046,721): C_{65..127} < 29.599875 < 56.0 and C_{128} < 26.809307 < 50.720525 (-47.1% vs classical Rankin), plus unconditional dM^2 separable-norm x^p Behrend curvature lock for all p >= 2; (2) B01 universal p<k collapse, (Z/4Z)^n 2-torsion parity-fiber dichotomy, 5 new exact order 12-16 non-abelian extremals D_12(8,3), Dic_12(4,3), D_14(6,4), D_16(8,3), Q_16(6,3), and exact 2:1 D_12 vs Dic_12 involution phase split (7 vs 1); (3) B20 FIRST pure-kernel UT_4(Z) exact 3-step nilpotency Z_3, all-depth Host-Kra tower Delta^s(t^s)=s!, proved 4-stage butterfly FWHT equivalence, unconditional F_2^4 5D-cube U^5=1 via pigeonhole linear dependence, and FIRST pure-kernel 4-level strict Gowers hierarchy U^2(31/256) < U^3(197/512) = U^4(197/512) < U^5(1) on F_2^4; (4) B21 FIRST pure-kernel prime-field homometric pair on F_13 (A={0,1,2,3,6,10} vs B={0,1,2,4,5,8}: identical autocorrelation/linear spectrum/Lambda_3*=12 yet Lambda_4*(A)=6 vs Lambda_4*(B)=0), exact integer Pinsker TV chi^2 control, and Kelley-Meka Stage-1 log-loss law theta_3 = 1/(a+b); (5) B03/B04/B16/B17/B18/B19/B23 discrete Bourgain nil-Bohr regularity & Heisenberg cocycle annihilation, all-m asymmetric 4-AP & >=25x all-prime off-diagonal separation, exact integer-interval Varnavides supersaturation, ||nu||_infty-free L^2-majorant transference, skewed (0,1,2,4) U^3 cube-dilation & strict separations at N in {4,7,12,14}, M04 single-atom conditioned cubic regularity & exact F_5^2/F_7^2 bias-to-slice-rank, and all-prime AG(2,p) 3-tier SOS_2 < LineLP_1 < HypLP_1 duals with AG(2,5) 11<=r_4<=13 & AG(2,7) 22<=r_5<=25.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, zero sorry, zero admit, zero native_decide, Ubuntu lake env leanchecker --fresh ElevenBlindspots & Solution exit 0 + live sorry tamper rejection)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 16 Lean 4.36.0 files (5,098 lines, 136 theorems, 64 audited crown declarations) compile with zero Mathlib, autoImplicit=false, warningAsError=true, zero sorry/admit/native_decide, pass VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound], pass Ubuntu leanchecker --fresh ElevenBlindspots & Solution (exit 0), 7 adversarial negative controls, and AST-audited zero-float Python oracle + live sorry tamper test in CI #51212470512. Erdos Problem #142 ($10,000), asymptotic r_3/r_4/r_k bounds, Rankin asymptotic exponent 1/ceil(log_2 k), ergodic Z_{k-2} oracles, reverse partition-rank degree D, and full analytic nil-Bohr/sparse transference over Z remain OPEN worldwide. Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-eleven-blindspots && sha256sum --strict -c CHECKSUMS.sha256 && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh ElevenBlindspots && lake env leanchecker --fresh Solution && python3 scripts/verify_eleven_blindspots.py --with-lean
```
