# Evidence & Falsification Dossier — `0TH-2026-108`

**Title:** Zero-Mathlib Machine-Checked Pillars in Additive Combinatorics: All-Power Furstenberg-Sarkozy, All-Prime Sanders-Freiman-Ruzsa, Convex-Hierarchy-Gowers Bridges, All-1 (mod 4) Shannon Capacity, and Universal 3D Corners  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners |
| Pinned Git Submodule | `repos/erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners` @ `eed99874df7bd8b2c32b0cccf64f78bc02622c72` |
| GitHub Release | https://github.com/0thernes/erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-108_erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners/Donahue_2026_Wave8_Apex_AllPower_Sarkozy_AllPrime_Sanders_Lasserre_3DCorners.pdf` |
| Frozen PDF SHA-256 | `ba0a8a3ab56196209990bf42c2155bbf8d49060b0b9b1994ed3a73f2cdc9067c` |
| arXiv / Source Bundle SHA-256 | `7959ca70ec9e6df64cdc334b6d7fa5c5e84fb8d12a7b64c8b11055a2fb905630` |
| CI Verification Run | https://github.com/0thernes/erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners/actions/runs/51940378599 |
| Software Heritage SWHID | `swh:1:rev:eed99874df7bd8b2c32b0cccf64f78bc02622c72` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar Wave-8 Apex Suite (19 Lean files, 30,761 lines, 705 proved theorems [626 public, 912 total decls], 62/62 audited declarations strictly within [propext, Classical.choice, Quot.sound], 18 Palomar Challenge/Solution targets, 7 paired non-vacuity/negative controls, Ubuntu CI #51940378599 SUCCESS, DigiCert RFC 3161 TSA ab0f41d1, SWH revision swh:1:rev:eed99874df7bd8b2c32b0cccf64f78bc02622c72, 8-page 0-warning 0.00-pt Tectonic AMS-LaTeX monograph) establishing five pillars around Erdos Problem #142 (R374-R378): (1) Unconditional all-power k >= 2 quantitative Furstenberg-Sarkozy theorem over Z (|A|^{2^{k+2}} floor(log_2 N) <= C_k N^{2^{k+2}}), density-zero corollary, and explicit cubic/quartic cases via exact Q[i] Weyl differencing & major/minor arcs; (2) Unified all-prime p >= 2 Q[i] Fourier analysis over F_p^n mechanizing Sanders's (2012) O(log^4(2/alpha)) quasipolynomial Bogolyubov-Ruzsa lemma and Meshulam's (1995) r_3(F_p^n) <= 2p^n/n; (3) All-prime p >= 2 Ruzsa triangle inequality, Petridis's lemma, Plunnecke-Ruzsa, Ruzsa covering, Sanders quasipolynomial Freiman-Ruzsa, OP-13 quasipolynomial U^3 bracket linearization, and odd-prime symmetric quadratic phase integration (incl. explicit F_5^n specialization); (4) NEW THEOREMS closing Blindspot B23: universal all-k >= 3, all-prime p > k exact separation SOS_2(k,p) = (p(k-2)+1)/(p(k-1)) < (k-1)/k = SA_k(k,p) = LP_1(k,p) (exact gap (p-k)/(pk(k-1)) > 0) for arbitrary non-symmetric PSD moment matrices, plus all-prime p >= 5 degree-3 4-AP SOS -> U^2 (2|A| > p) and degree-4 5-AP SOS -> U^3 (2|A| >= p+2) bridges over Z/pZ; (5) NEW THEOREMS: complete all-(n = 1 mod 4, n >= 17) D=8 Shannon capacity independent sets beating Hales extending through C_133 (M=1,203,683, size 376,633,278,555,443, margin +5,557,742,606,402), plus universal non-Abelian 3D right-right corner bounds including the five-corner mod-2 parity theorem proving 4|A| < 3|G|^3 strictly for every non-exponent-2 finite group, pure-kernel c_3(Z/2Z)=6 and c_3(Z/3Z)=18, order-4 2D-tie vs. 3D-split (c_2(Z/4Z)=8=c_2(F_2^2) vs 42 <= c_3(Z/4Z) <= 47 < 48 = c_3(F_2^2)), and universal subgroup-coset density caps 2/3 (giving c_3(S_3) <= 144) and 47/64.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, relaxedAutoImplicit = false, warningAsError = true, 19 Lean files, 30,761 lines, 705 proved theorems [626 public, 912 total proof-module decls], 62/62 audited declarations strictly within [propext, Classical.choice, Quot.sound], 18 Palomar Challenge/Solution specs, 7 paired non-vacuity/negative control bundles + non-Abelian S_3 instantiation, Ubuntu CI #51940378599 SUCCESS passing lake build + independent leanchecker --fresh Solution + audit_lean_suite.py & live Lean kernel negative tamper rejection + check_readme_axioms.py + AST zero-float zero-ast.Div Python oracle with tamper test + 43/43 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave8Apex.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 19 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, relaxedAutoImplicit=false, warningAsError=true, 0 sorry in proof modules, 0 admit, 0 native_decide, 0 maxHeartbeats, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 62/62 declarations strictly within [propext, Classical.choice, Quot.sound]; Ubuntu CI #51940378599 passes lake build, independent leanchecker --fresh Solution, audit_lean_suite.py (+ live Lean 4.36.0 kernel negative tamper rejection), check_readme_axioms.py, AST zero-float zero-ast.Div Python oracle verify_wave8_apex.py --tamper-test, and 43/43 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA ab0f41d1 sealed on CHECKSUMS.sha256; SWH revision identifier swh:1:rev:eed99874df7bd8b2c32b0cccf64f78bc02622c72 recorded (anonymous Save Code Now snapshot endpoint returned HTTP throttle on 2026-12-26; doi: null, no external DOI minted). Scope boundaries: Pillars 1-3 (R374-R376) are zero-Mathlib mechanizations of classical theorems (Sanders quasipolynomial FR rather than GGMT polynomial PFR); for Z/4Z Lean proves 42 <= c_3(Z/4Z) <= 47 < 48 (strict split from F_2^2; exact MILP upper bound 42 is not claimed kernel-checked here); Erdos Problem #142 ($10,000), Bloom-Maynard log-power Sarkozy formalization, asymptotic r_4(N) over Z, and exact Theta(C_n) (n >= 7) remain OPEN WORLDWIDE (0 / 2,000 grand Mega-Atlas problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners && sha256sum -c CHECKSUMS.sha256 && lake build && lake env leanchecker --fresh Solution && python3 scripts/audit_lean_suite.py && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave8_apex.py --tamper-test
```
