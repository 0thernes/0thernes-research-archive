# Evidence & Falsification Dossier — `0TH-2026-082`

**Title:** Seventeen-Metric Sovereign Formalization Across the Erdos Problem #142 Battlespace: Tier-5/6/7 Rankin Records, Binary-Syndrome Odd-Cycle Shannon Capacity, Consecutive Paley-Sarkozy Extremals to p=401, Non-Abelian Roth Numbers to F_21, and Mod-4 Saturation  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v67 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v67` @ `7a72d7859c03cd3903e19af727a130c497574a74` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v67/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-082_erdos-142-battlespace-campaign-v67/Donahue_2026_erdos142_battlespace_campaign_v67.pdf` |
| Frozen PDF SHA-256 | `86468359f6fac604372fd73ddfa142b4631cbc9656fb27ef9f9b5eab17559558` |
| arXiv / Source Bundle SHA-256 | `5217914ff0a2d93bc1016962ed957a0250528557911c8ba238ebb890d4eac40d` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v67/actions/runs/51219801895 |
| Software Heritage SWHID | `swh:1:rev:7a72d7859c03cd3903e19af727a130c497574a74` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization suite (10 files, 5,290 lines, 132 theorems/lemmas, 48/48 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across CampaignV67 & Solution, AST-audited zero-float zero-ast.Div Python oracle with 12/12 negative controls and live sorry/false tamper rejection, 7-page 0-warning AMS-LaTeX monograph) attacking all 17 split/contested ISR-IPB battlespace metrics (M01, M03, M04, M07, M14, M17, M18, M19, M24, M25, M26, M27, M29, M30, M31, M38, M40): (1) Seven new all-time Tier-5 Rankin constant records k=26..32 (C_26<9.603735 down to C_32<8.908207, cutting Lewis 9.098392 by 0.190185), ten sharpened Tier-6 records k=52..61 (down to C_61<16.059882), 64 pure-kernel Tier-7 records k=65..128 (C_k<29.599875<56.0, C_128<26.809986), all-tier O'Bryant identity, and unconditional all-degree p>=2 dM^2 Behrend curvature lock; (2) Universal all-b, all-r binary-syndrome cyclic quotient Shannon capacity engine certifying ten new odd-cycle lower bounds (C_17, C_21, C_25>12.351780 beating MathWorld, first-ever b=3 D=12 certifications C_27>13.221152, C_35>17.196566, C_43>21.181998, C_45>22.053265, plus C_31>15.066437, C_39>19.065443, C_41>20.361390); (3) Affine QR-transitivity paired with a proved-sound zero-bitwise GMP Tomita-MCQ solver certifying exact independence numbers alpha(Paley(p)) for all 13 consecutive primes 269<=p<=401 (269->8, 277->8, 281->7, 293->8, 313->8, 317->9, 337->9, 349->9, 353->9, 373->8, 389->9, 397->9, 401->9), extending unbroken formal Paley-Sarkozy coverage to all 38 consecutive primes p=1(mod 4) <= 401; (4) Unconditional all-t constructive Erdos #160 upper bound h(23^t)<=7^t (0.620<log_23(7)<0.621); (5) Exact (r_3^prog(G), r_3^eq(G)) determinations (true x*z=y^2) for 10 non-abelian groups of orders 12-21 including D_18(8,10), F_20(6,8), and F_21(7,7), plus all-q Bose AG(3,q) cap bound |C|<=q^2+1 and r_4(F_5)=3, r_4(F_7)=4; (6) New unconditional all-N mod-4 parity 3-AP saturation bound 800*N <= 1003*|A|^2 + 800 (s_3(N)>=0.8931*sqrt(N-1), +9.38% sharper than sqrt(2/3)*sqrt(N) for every N) + witnesses to N=26; (7) Formal refutation of binary optimality for the natural 4-AP ILP (n=5,12) paired with an unconditional all-n support-gap law 5(j-i)>=n; and (8) Unconditional all-d F_2^d Gowers U^{d+1}=1, strict U^2<U^3<U^4<U^5=1 on F_2^4, exact UT_4(Z) 3-step nilpotency, F_5^3 4-AP deficit & F_7^2 5-AP skew witnesses, all 5 2026 ghost windows, biased (1:b) Erdos-Selfridge round invariance + exact AE3 N=4..8 & MB4 [11], deterministic 3-uniform hypergraph container soundness + Shearer-Scott-Sokal bound, and universal coprime CRT & sharp half-base (2x<b) carry-free digital lifts.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 10 Lean files, 5,290 lines, 132 theorems/lemmas, 48/48 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across CampaignV67 & Solution)
- **Library Entry Point:** `CampaignV67.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 Lean 4.36.0 files compile cleanly with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit=false, warningAsError=true, pass VerifyAxioms.lean (48/48 crowns strictly in [propext, Classical.choice, Quot.sound]) and fresh independent Ubuntu lake env leanchecker --fresh across CampaignV67 & Solution (CI #51219801895), and pass the AST-audited zero-float zero-ast.Div Python 3 oracle with 12/12 negative controls and live sorry/false tamper rejection. Erdos Problem #142 ($10,000), unconditional asymptotic r_3/r_4/r_k breakthroughs, improving Rankin's exponent 1/ceil(log_2 k), asymptotic Erdos #160, and Singularities S1-S5 remain explicitly OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v67 && sha256sum -c CHECKSUMS.sha256 && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh CampaignV67 && lake env leanchecker --fresh Solution && python3 scripts/verify_v67.py --with-lean
```
