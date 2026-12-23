# Evidence & Falsification Dossier — `0TH-2026-087`

**Title:** A Zero-Mathlib Lean 4 Formalization Across the Five Grand Singularities (S1-S5) of the Erdos Problem #142 Battlespace  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-singularities-s1-s5-wave4 |
| Pinned Git Submodule | `repos/erdos-142-singularities-s1-s5-wave4` @ `b31016cef572f2db85200c8fd08e37861959595d` |
| GitHub Release | https://github.com/0thernes/erdos-142-singularities-s1-s5-wave4/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-087_erdos-142-singularities-s1-s5-wave4/Donahue_2026_erdos142_singularities_s1_s5_wave4.pdf` |
| Frozen PDF SHA-256 | `5a043e94de41100365ee10e91778756bee7ec28ffbb1fe58aec6efa8565968ab` |
| arXiv / Source Bundle SHA-256 | `3af74e382abade81df6f3b0199754f81940ee30b3a1adb025951ea8a89a3c65c` |
| CI Verification Run | https://github.com/0thernes/erdos-142-singularities-s1-s5-wave4/actions/runs/51274858771 |
| Software Heritage SWHID | `swh:1:snp:2f607a309fb66fa4fa4be8235a94863f8fecdc2e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (11 files, 8,617 lines, 390 decls / 278 theorems, 64/64 audited crowns strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Wave4Singularities & Solution exit 0, AST-audited zero-float zero-ast.Div Python oracle + live sorry/1=2 tamper rejection, 10-page 0-warning 0-overfull AMS-LaTeX monograph): (S1) all-n exponential box^3 flat-box blindspot (N^6 vs <= N^5, decay <= 2^{-n/2}, 0-axiom maximality) + NOF discrepancy lb + all-n 3*c_3(F_3^n) <= 2*27^n + all-n 4*sq_2(F_2^n) <= 3*4^n (exact 3,12) + exact cyclic squares sq_2(Z/2..5Z) = 3,6,10,16; (S2) zero-log pure-integer non-abelian finite-group GGMT entropic Ruzsa triangle inequality (valid for EVERY finite group G without commutativity) + subgroup zero-distance + sharp additive energy 3*E(A) <= 2|A|^3+|A| (attained by every AP) + universal Z-boundary Shannon entropy leakage 4^(k^2)*N(U_A-U_A') <= (3k)^(k^2) (>= log_2(4/3) bits for all k>=2) + constructive Ruzsa Covering Lemma on Z; (S3) universal mod-8 refutation of Berend-Bilu (y^2-2)(y^2-3)(y^2-6), constructive CRT + odd-prime/2-adic Hensel proof that Q(y)=(y^2-13)(y^2-17)(y^2-221) has zero rational roots yet a root mod EVERY m>=1, all-odd-prime quadratic Sarkozy |A|^2 <= p, 4-term PET {0,y,2y,y^2} over F_p (p>=5), exact {0,y,y^2} (p=3..23, witness 29), exact {0,y,2y,y^3} (p=5..17, witness 19), and quintic Sarkozy (p=11,31,41 exact; witnesses 61,71; 20-pt resonance spike at p=101); (S4) all-prime p>=5 symmetric trilinear integration, exact char-3 classical cubic integrability iff 3|c_iii, Tao-Ziegler non-classical Z/9Z cubic phase phi(x)=2*(x%3), Freiman 2-hom affineness & alternating det_3 obstruction, and zero-division 20-variable Step-4 BCH on UT_5(Z) (scale 1,327,104) with 0-axiom nontrivial step-4 bracket [Y',[X',[X',Y']]]_{0,4}=2; (S5) exact all-odd-N LP_1 = Local_2 = 2N/3 and lifted SA_2 = 4N/7 (N>=5, 7*r_3(Z/NZ)<=4N, strict gap r_3(Z/7Z)=3<4), exact Lasserre Level-1 Schur form 49*1^T(Y-xx^T)1 = 2N(7-N) < 0 refuting the uniform SA_2 optimum for ALL N>=8 (sharp threshold N=7), all-p Kelley-Meka L^p boost & 4-factor log-loss collapse, p-adic valuation sphere k-AP refutation, carry-coupled gains (M=4,5,6), and 7 new D=8 odd-cycle Shannon capacity records (C_63, C_65, C_67, C_69, C_73, C_77, C_81).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files, 8,617 lines, 390 declarations / 278 theorems, 64/64 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Wave4Singularities & Solution exit 0)
- **Library Entry Point:** `Wave4Singularities.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 production Lean files compile in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, pass VerifyAxioms.lean (64/64 crowns strictly in [propext, Classical.choice, Quot.sound]) and Ubuntu leanchecker --fresh Wave4Singularities & Solution (CI #51274858771 SUCCESS, SWH full snapshot swh:1:snp:2f607a309fb66fa4fa4be8235a94863f8fecdc2e, DigiCert TSA 0xCCC8702D6BBEA4725BAF2E73A820319B), and pass AST-audited zero-float Python oracle (scripts/verify_wave4_s1_s5.py --with-lean + live sorry & 1=2 tamper rejection). Self-contained cross-check c_3(Z/3Z)=18 is credited to 0TH-2026-085 and not double-counted as new; cross-pillar couplings in GrandBridgeAndControls.lean are explicitly tagged REDUCTION_ONLY. Erdos Problem #142 ($10,000), asymptotic S1-S5 frontiers, integer r_k(N), Rankin exponent 1/ceil(log_2 k), and exact Theta(C_n) (n>=7) remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-singularities-s1-s5-wave4 && sha256sum -c CHECKSUMS.sha256 && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh Wave4Singularities && lake env leanchecker --fresh Solution && python3 scripts/verify_wave4_s1_s5.py --with-lean
```
