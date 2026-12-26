# Evidence & Falsification Dossier — `0TH-2026-125`

**Title:** Unified All-Odd-Cycle Shannon Capacity Closure via Constructive Baumert Expansion, Universal All-k Round-3 Sherali-Adams Hierarchy, Complete D <= 5 Step-Subset D-Flow Classification, and Exact Cyclic 5-AP Extremals (n = 14-24)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Information Theory / Convex Relaxations / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns |
| Pinned Git Submodule | `repos/erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns` @ `e216c373db3f4e6182f4dcea5ae47fd6d4c19a4b` |
| GitHub Release | https://github.com/0thernes/erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-125_erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns/Donahue_2026_Wave9_AllOddShannon_SA3_DFlow_M19_M21_Crowns.pdf` |
| Frozen PDF SHA-256 | `67e0ac34677c0c636e4d2605fa250885df7279f476170b6bdef41b779a10f0df` |
| arXiv / Source Bundle SHA-256 | `b962afa2dd7f72911ea5749fe5177a47d8069ac4785b62102fe0253f2e178189` |
| CI Verification Run | https://github.com/0thernes/erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns/actions/runs/51989982838 |
| Software Heritage SWHID | `swh:1:snp:fc52fb63ed4360677a7f0ed94d499fefb5cd5c9a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 suite (12 Lean files, 6,965 lines, 177 verified theorems/lemmas, 58/58 audited declarations strictly within [propext, Classical.choice, Quot.sound], 12 Palomar Challenge/Solution targets, 8 paired non-vacuity/adversarial controls, 331/331 AST zero-float Python oracle checks + 6/6 tamper rejections, Ubuntu CI #51989982838 SUCCESS, DigiCert RFC 3161 TSA, SWH swh:1:snp:fc52fb63ed4360677a7f0ed94d499fefb5cd5c9a) establishing four zero-overlap pillars (Results R439-R442; manuscript draft header 0TH-2026-108): (1) constructive general Baumert interval expansion C_n^(box D) -> C_(n+2)^(box D) (n >= 5), exact odd-cycle pair-weight identity W(n,z) = n + 4 + 1_{z in {0,1,2,n-1}}, O(1) modular hit counter, unified ALL-odd-cycle (2m+1 >= 17) D=8 Shannon capacity closure strictly beating Hales (m^2 + floor(m/2))^4, constructive graduation of all 19/19 same-power D=8 improvements over Ahmed (v1.0.0) across C_31..C_103, and 8 new constructions C_107..C_135 reaching alpha(C_135^(box 8)) >= 424,400,205,554,375; (2) exact Round-3 Sherali-Adams value SA_3(H) = ((k-1)(k^2-3k+3)/(k^3-3k^2+5k-2))*N on every 3-(N,k,lambda_3) design (k >= 3), strict four-level separation SA_3 < Lasserre_1 < SA_2 < SA_1 for all N > k^2-k+1 with universal floor SA_3/N >= 6/13, and exact unrestricted SA_3(Z/17Z, 4-AP) = 21/2 < 35/3 < 153/13 < 51/4 via a 5-template AGL(1,F_17) integer dual (11,15,28,8,14); (3) universal all-k finite-step D-flow sandwich r_k(N)/(N+D) <= beta_k(D) <= r_k(N)/N, orbit-direction-avoidance and cleared-integer alteration gates, universal mod-3-free invariant beta_3(S) = 2/3, and complete pure-kernel Karp-potential + cycle-witness classification of all 31/31 nonempty step subsets S subseteq {1..5} (incl. beta_3({3,5})=5/8, beta_3({1,3,5})=6/11, period-26 beta_3({1,3,4,5})=6/13); (4) universal subgroup-coset ceiling r_k^cyc(Z/((k+1)t)Z) <= (k-1)t (zero-search r_5^cyc(Z/24Z) = 16), complete pure-kernel exact cyclic 5-AP table n = 14..24 via 5-bit-packed preorder refutation streams (certifying the non-monotonic dip 12 > 10 > 9 at n=15,16,17 and r_5^cyc(Z/23Z) = 13), and scoped 4c rank-1 coarea and full-bin vs. subfibre energy barriers.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit=false, warningAsError=true, 12 Lean files, 6,965 lines, 177 verified theorems/lemmas, 0 sorry, 0 admit, 0 native_decide, 58/58 audited declarations strictly within [propext, Classical.choice, Quot.sound], leanchecker --fresh Wave9Crowns & Solution GREEN, 12 Palomar Challenge/Solution targets, 8 paired non-vacuity/adversarial controls)
- **Library Entry Point:** `Wave9Crowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in standalone zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 custom axioms across 12 Lean files, 6,965 lines, 177 verified theorems/lemmas); VerifyAxioms.lean audits 58/58 exported declarations strictly within [propext, Classical.choice, Quot.sound]; Ubuntu CI #51989982838 passes lake build Wave9Crowns Solution VerifyAxioms, independent leanchecker --fresh Wave9Crowns & Solution, scripts/check_readme_axioms.py, AST zero-float/zero-ast.Div Python oracle scripts/verify_wave9.py --tamper-test (331/331 checks + 6/6 tamper rejections incl. live Lean 4.36.0 kernel rejection), and 36/36 sha256sum --strict -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA (Dec 26 18:28:12 2026 GMT) and permanent Software Heritage snapshot swh:1:snp:fc52fb63ed4360677a7f0ed94d499fefb5cd5c9a (doi: null). Note: the frozen v1.0.0 monograph header carries its pre-registration draft identifier 0TH-2026-108 (R374-R377); its canonical collision-free archive ID is 0TH-2026-125 (R439-R442). Scope boundaries: Erdos Problem #142 ($10,000), exact Theta(C_n) for odd n >= 7, higher-round SA_r/SOS_r asymptotics on integer progressions, and asymptotic 4c < 2.50 remain OPEN WORLDWIDE (0/2,000 grand Mega-Atlas problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns && sha256sum --strict -c CHECKSUMS.sha256 && lake build Wave9Crowns Solution VerifyAxioms && lake env leanchecker --fresh Wave9Crowns && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave9.py --tamper-test
```
