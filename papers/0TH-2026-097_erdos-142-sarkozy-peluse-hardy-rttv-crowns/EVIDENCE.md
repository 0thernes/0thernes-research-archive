# Evidence & Falsification Dossier — `0TH-2026-097`

**Title:** Hardy-Field ExpLogExpr AST (#10614), Quantitative Furstenberg-Sarkozy over Z, All-Odd-Prime Peluse Polynomial Szemeredi and Ten Exact Primes, Constructive RTTV/Green-Tao Transference, Rado-Brauer Ramsey, and Complete Order-6/Order-8 Non-Abelian Corners in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-sarkozy-peluse-hardy-rttv-crowns |
| Pinned Git Submodule | `repos/erdos-142-sarkozy-peluse-hardy-rttv-crowns` @ `281269c839d9367564ba74ef567bea682bfe0cdc` |
| GitHub Release | https://github.com/0thernes/erdos-142-sarkozy-peluse-hardy-rttv-crowns/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-097_erdos-142-sarkozy-peluse-hardy-rttv-crowns/Donahue_2026_sarkozy_peluse_hardy_rttv_crowns.pdf` |
| Frozen PDF SHA-256 | `eb64904105e6dd8a522795364e5fd7672a5d07b7efa451b1d7427ec7f3b1c4ef` |
| arXiv / Source Bundle SHA-256 | `ae34983b7b38084c5d8b78a2a07729c6caada02f419d4a79df8adcebc45fc4f3` |
| CI Verification Run | https://github.com/0thernes/erdos-142-sarkozy-peluse-hardy-rttv-crowns/actions/runs/51360031831 |
| Software Heritage SWHID | `swh:1:snp:d791cfb7981f7f8e049077b4249a189ad390dcae` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (31 Lean files [30 non-Challenge], 23,543 lines [23,379 non-Challenge], 1,156 theorems, 63/63 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 5/63 strictly choice-free, Ubuntu CI #51360031831 GREEN passing lake build, 63/63 axiom audit, independent transitive leanchecker --fresh Solution, live Lean kernel tamper rejection, 55/55 sha256sum -c CHECKSUMS.sha256, and AST zero-float zero-ast.Div Python oracle, DigiCert RFC 3161 TSA 23b435c6, 9-page 0-warning 0.00-pt AMS-LaTeX monograph) across five zero-overlap pillars surrounding Erdos Problem #142: (1) direct formalization and mathematical resolution of google-deepmind/formal-conjectures#10614 (pinned 1bec1665): 9-constructor Real.ExpLogExpr Hardy-field AST Godel countability (encode_injective), choice-free symbolic deriv/iterDeriv preservation of eventual well-definedness, unconditional Behrend sphere witness excluding all sublinear power laws N^{1-1/m} (k >= 3), Hardy asymptotic doubling and Angle 28 forcing, and strict Big-Theta vs asymptotic (~) oscillation separation; (2) quantitative Furstenberg-Sarkozy over Z (|A|^2 * log2(N) <= 2^20 * N^2 for all N >= 2) and qualitative density-zero corollary via exact rational DFT and Gauss sums over Q[i]; (3) all-odd-prime Peluse-Bourgain-Chang polynomial Szemeredi power saving |A|^12 <= 8192 * p^11 for {x, x+y, x+y^2} (both y != 0 and distinct triples) plus pure-kernel (0 native_decide) exact extremals r_poly^dist(F_p) across ALL 10 consecutive odd primes 3 <= p <= 31: 2, 2, 3, 4, 4, 5, 5, 6, 7, 7; (4) constructive zero-Hahn-Banach RTTV (2008) Dense Model Theorem + Green-Tao sparse 3-AP transference over all finite cyclic groups Z/NZ with zero ||nu||_infty dependence and explicit unbounded-spike majorant non-vacuity (max nu_M = M -> infinity, exact mean 1), mitigating B17; and (5) general all-(k,r) Van der Waerden (1927), Brauer (1928), all-r Schur (1916), and general all-equation Rado Necessity (1933), coupled with universal involution (2|A| <= |G|^2) and subgroup-coset (c_2^RR(G) <= [G:H]^2 c_2^RR(H)) right-right corner bounds, strict Order-6 non-Abelian separation c_2^RR(S_3) = 18 > 15 = c_2(Z/6Z), and complete pure-kernel Order-8 classification across all five groups of order 8 sharded over 12 parallel Lean modules: (Z/2Z)^3 = 24, Z/2Z x Z/4Z = 24, Z/8Z = 26 vs D_8 = 32, Q_8 = 32 (+6 to +8 strict non-Abelian excess).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 31 Lean files [30 non-Challenge + isolated Challenge.lean], 23,543 lines [23,379 non-Challenge lines], 1,156 theorems, 63/63 audited flagship & control declarations strictly within [propext, Classical.choice, Quot.sound] with 5/63 strictly choice-free [propext, Quot.sound], Ubuntu CI #51360031831 SUCCESS passing lake build + 63/63 VerifyAxioms README drift check + independent transitive leanchecker --fresh Solution + live Lean 4.36.0 negative tamper rejection + 55/55 sha256sum -c CHECKSUMS.sha256 + AST zero-float zero-ast.Div Python oracle & tamper tests)
- **Library Entry Point:** `SarkozyPeluseHardy.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 31 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry (in all 30 non-Challenge proof/audit files; isolated Challenge.lean holds explicit interface targets), 0 admit, 0 native_decide, 0 floats, 0 heartbeat/recursion overrides; VerifyAxioms.lean audits 63/63 declarations strictly within [propext, Classical.choice, Quot.sound] (5/63 strictly choice-free); Ubuntu CI #51360031831 passes lake build, 63/63 README axiom-drift check, independent transitive leanchecker --fresh Solution, live Lean negative tamper rejection, 55/55 sha256sum -c CHECKSUMS.sha256, and AST zero-float zero-ast.Div Python oracle with negative tamper tests; DigiCert RFC 3161 TSA token CHECKSUMS.sha256.tsr (SHA-256 23b435c6...) and Software Heritage permanent snapshot swh:1:snp:d791cfb7981f7f8e049077b4249a189ad390dcae. Classical authors credited explicitly: Hardy (1910), Schur (1916), Van der Waerden (1927), Brauer (1928), Rado (1933), Behrend (1946), Furstenberg (1977), Sarkozy (1978), Green-Tao (2008), Reingold-Trevisan-Tulsiani-Vadhan (2008), Bourgain-Chang (2017), and Peluse (2018). Erdos Problem #142 ($10,000), whether r_k(N) lies in the exp-log Hardy field, Bloom-Maynard (2022) log^{-c log log log N} Sarkozy savings, general integer polynomial Szemeredi, prime W-trick pseudorandomness and higher-k >= 4 relative Szemeredi over Z, Rado sufficiency, and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-sarkozy-peluse-hardy-rttv-crowns && sha256sum -c CHECKSUMS.sha256 && lake build SarkozyPeluseHardy Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && python3 scripts/verify_crowns.py --tamper-test
```
