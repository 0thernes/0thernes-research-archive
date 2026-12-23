# Evidence & Falsification Dossier — `0TH-2026-084`

**Title:** A Ten-Frontier Zero-Mathlib Lean 4 Formalization Sweep Across the Erdos Problem #142 Battlespace (F1, F3, F4, F5, F7, F8, F9, F10, F11, F12)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-ten-frontiers-sweep |
| Pinned Git Submodule | `repos/erdos-142-ten-frontiers-sweep` @ `350c62d9e16465c35abe1841941f831632e14630` |
| GitHub Release | https://github.com/0thernes/erdos-142-ten-frontiers-sweep/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-084_erdos-142-ten-frontiers-sweep/Donahue_2026_erdos142_ten_frontiers_sweep.pdf` |
| Frozen PDF SHA-256 | `d88b7ee76d288fcd8e058bbee1e96c13ac20fb3f43856a369e1d1c76ebdac10c` |
| arXiv / Source Bundle SHA-256 | `d3b5c2cec3614eeb0c20eaea0938a6bf23ba68db1e355ad408b94ca0ed9f2f90` |
| CI Verification Run | https://github.com/0thernes/erdos-142-ten-frontiers-sweep/actions/runs/51221684150 |
| Software Heritage SWHID | `swh:1:rev:350c62d9e16465c35abe1841941f831632e14630` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization suite (15 proof files, 9,587 lines, 275 theorems, 82/82 audited crowns strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & TenFrontiers exit 0, AST-audited zero-float zero-ast.Div Python oracle with 12 adversarial negative controls + live sorry tamper rejection, 9-page 0-overfull AMS-LaTeX monograph, DigiCert RFC 3161 TSA serial 0xA00B84428D64F7EE6BAD101F8DFFD8A3) spanning ten Erdos #142 battlespace frontiers (F1, F3, F4, F5, F7, F8, F9, F10, F11, F12): (1) F1 odd-N 3-AP-free energy excess, popular sum translate, all-p>=2 dM^2 Behrend curvature lock, and Kelley-Meka log-loss accounting theta_3 = 1/(a+b); (2) F3/F4 pure-integer 4-AP GvN U^3 control (gcd(N,6)=1), exact Green #13 F_5^2 quadric skew (|A|=7, T_4=7), <=2dR quadratic regularization, cubic cascade separation, exact 3-step nilpotency of UT_4(Z), and Killer-A root collapse; (3) F5 zero-float QRat atanh Tier-7 Rankin sweep across all 64 lengths k=65..128 (C_k<29.603, C_128<26.812, -47.14%/-52.12% vs Rankin 56, extending certified horizon to 126 lengths k=3..128); (4) F7 pure-kernel exact c_2(Z/7Z)=22, exact r_3(F_5^2)=6 & r_5(F_5^2)=16 via AGL(2,5) MRV B&B, and 16 consecutive Paley-Sarkozy exact closures 269<=p<=433 (alpha(P_433)=11, pushing past p=401) via depth-9 BoolTree + universal greedy-peeling clique refuter; (5) F8 complete cyclic 3-AP ILP classification strictly binary iff n not in {3,4,5,6,10} (discovering sporadic n=10 non-binary optimum) plus k=4 non-binary ILP refutations at n in {11,12} (9>8); (6) F9 first zero-Mathlib proof of Naslund all-order (k>=2) partition-rank diagonal theorem |A|<=prank_k(T) via scratch F_p Gaussian elimination plus unbounded order-4 separation prank_4=1 vs srank_4>=m; (7) F10 unconditional dihedral doubling r_3^{prog}(Dih(A))=2*r_3(A), all-odd-prime anisotropic section r_3^{prog}(Heis_3(F_p))>=p^2 yielding tight 25<=r_3^{prog}(Heis_3(F_5))<=30 (-40% vs v65), and complete exact (r_3^{prog}, r_3^{eq}) atlas for ALL 19 non-abelian groups 12<=|G|<=24 (incl. F_21, S_4, SL_2(F_3)); (8) F11/F12 exact 3-AP saturation s_3(13..17) & witnesses s_3(18..28), Erdos #160 records h(45)<=6 & h(60)<=7, exact Maker-Breaker dual thresholds M_MF(3)=5 & M_BF(3)=10 (2:1 amplification), unconditional all-j>=1 C_{16j+1} D=4 Shannon infinite family j(16j+1)^3, and 7 new D=8 odd-cycle Shannon records extending past C_49 through C_53>=26.369317810312, C_57>=28.365225544432, and C_61>=30.361757779454.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 15 proof Lean files / 16 total, 9,587 proof lines, 275 proved theorems, 82/82 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & TenFrontiers exit 0)
- **Library Entry Point:** `TenFrontiers.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 15 proof Lean files plus Challenge/Solution/VerifyAxioms compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, zero sorry, zero admit, zero native_decide, pass VerifyAxioms.lean (82/82 crowns strictly in [propext, Classical.choice, Quot.sound]) and independent Ubuntu leanchecker --fresh (CI #51221684150 BOTH JOBS SUCCESS), and pass AST-audited zero-float zero-ast.Div Python cross-checks plus 12 adversarial negative controls and live sorry-tamper rejection. Erdos Problem #142 ($10K), Erdos #3, asymptotic integer r_k(N), Rankin's 1/ceil(log_2 k) exponent, and exact Shannon capacities Theta(C_n) (n>=7) remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-ten-frontiers-sweep && sha256sum -c CHECKSUMS.sha256 && lake build TenFrontiers VerifyAxioms Challenge Solution && lake env leanchecker --fresh Solution && python3 scripts/verify_ten_frontiers.py --tamper-test
```
