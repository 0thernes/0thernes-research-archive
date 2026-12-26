# Evidence & Falsification Dossier — `0TH-2026-126`

**Title:** A Zero-Mathlib Lean 4 Five-Pillar Frontier Suite for Erdos #142: All-k D-Flow, All-Odd Shannon Capacity, 4c Obstructions, Ellenberg-Gijswijt 2.75510462, 66-Prime Paley-Sarkozy Closure, and Tier-11 Rankin Lower Bounds (k <= 2048)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Information Theory / Extremal Graph Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11 |
| Pinned Git Submodule | `repos/erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11` @ `fac65c4a43240135e71f3bfb00b802fa5bef9511` |
| GitHub Release | https://github.com/0thernes/erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-126_erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11/Donahue_2026_dflow_allk_shannon_allodd_4cbarriers_eg2755_tier11.pdf` |
| Frozen PDF SHA-256 | `f9e28dc568da959b1261081d6d4409f27ae76ed8a071ceca66ec2b108cfe4ea9` |
| arXiv / Source Bundle SHA-256 | `9570a37c405833ddf566d5936489b7ef1da7541ab7746592b19b1799c98f4a96` |
| CI Verification Run | https://github.com/0thernes/erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11/actions/runs/51991527145 |
| Software Heritage SWHID | `swh:1:snp:8f9e84922e15808ff9a5034ed31638c916bc9fdf` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar suite (18 Lean files [17 non-Challenge], 13,187 total lines [13,060 non-Challenge], 510 theorems/lemmas [503 non-Challenge], 47/47 audited declarations strictly within [propext, Classical.choice, Quot.sound] [14 choice-free, 2 zero-axiom], 7 Palomar Challenge/Solution targets, AST zero-float/zero-ast.Div oracle + live Lean tamper test, Ubuntu CI #51991527145 SUCCESS in 7m28s, DigiCert RFC 3161 TSA, permanent SWH swh:1:snp:8f9e84922e15808ff9a5034ed31638c916bc9fdf) establishing five verified pillars (Results R443-R447): (1) universal all-k D-Flow sharp D-zero periodic-to-interval sandwich, De Bruijn integer potential duality, exact all-prime plateau beta_p(D) = (p-1)/p (1 <= D < p), pure-kernel beta_3(3)=1/2, beta_3(4..8)=4/9, and beta_4(1)=3/4 > 2/3=beta_4(2..3), plus all-k F_p^m orbit-direction and alteration gates; (2) universal shifted Baumert interleaved contraction C_(n+2) -> C_n, exact pair-block weight and O(1) gcd-hit formula proving every odd cycle C_N (N=2m+1 >= 17) strictly beats Hales at d=8, improving all 14/14 published 3 mod 4 benchmarks C_31..C_83 and setting 13 new records C_87..C_135 (alpha(C_135^(box 8)) >= 424,400,205,554,375); (3) exact F_2 linear fiber cardinality and half-rank collision, rank-1 coarea and signed quadratic domination barriers, minimal non-additive cap escapes (6 > 4 in Z_5^2 and 20 > 16 in F_3^4 vs exhaustive product ceilings), and pure-integer Collatz-Wielandt carry-coupled rate >= 2.618; (4) end-to-end zero-Mathlib Ellenberg-Gijswijt / Tao slice-rank bound r_3(F_3^n) <= 3*(2.75510462)^n (all n >= 0, sharpening 2.756 and 2.755105), universal all-odd-prime square-field closure omega(P_(p^2)) = alpha(P_(p^2)) = p + 4b q215 cleared-integer wall audit, and five new pure-kernel balanced-cut O(1) GMP bit-packed Paley-Sarkozy closures (P_733, P_757, P_761, P_769, P_773, all omega=alpha=11) extending the unbroken certified chain from 61 to 66 consecutive p = 1 (mod 4) primes (<= 773); (5) world-first pure-kernel Tier-11 Rankin lower-bound sweep (k=1025..2048, extending the unbroken chain to 2,046 consecutive lengths k=3..2048; exact C_Rankin(11)=352, C_k < 234.614 for k<=2047 and C_2048 < 220.286 < 330.503), Tier-11 D=512 separating half-space (3^256), zero-Mathlib Behrend sphere, unconditional exclusion of all sublinear power laws r_k(N) <= C*N^(a/b), and explicitly labeled REDUCTION_ONLY dyadic reciprocal-sum bridge.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit=false, warningAsError=true, 18 Lean files [17 non-Challenge], 13,187 total lines [13,060 non-Challenge], 510 theorems/lemmas [503 non-Challenge], 0 sorry, 0 admit, 0 native_decide, 47/47 audited declarations strictly within [propext, Classical.choice, Quot.sound] [14 choice-free, 2 zero-axiom], leanchecker --fresh FrontierCrowns & Solution GREEN, 7 Palomar Challenge/Solution targets)
- **Library Entry Point:** `FrontierCrowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in standalone zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 custom axioms across 18 Lean files [17 non-Challenge], 13,187 total lines [13,060 non-Challenge], 510 theorems/lemmas [503 non-Challenge]); VerifyAxioms.lean audits 47/47 headline declarations strictly within [propext, Classical.choice, Quot.sound] (14 choice-free, 2 zero-axiom); Ubuntu CI #51991527145 passes lake build FrontierCrowns Solution, independent leanchecker --fresh FrontierCrowns & Solution, VerifyAxioms.lean + scripts/check_readme_axioms.py, AST zero-float/zero-ast.Div oracle scripts/verify_all.py --tamper-test (including live Lean 4.36.0 false-theorem rejection), and 38/38 sha256sum --strict -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA (Dec 26 18:41:08 2026 GMT) and permanent Software Heritage snapshot swh:1:snp:8f9e84922e15808ff9a5034ed31638c916bc9fdf (doi: null). Scope boundaries: Erdos Problem #142 ($10,000), exact asymptotic constants C_4a, C_4b, C_4c, exact Theta(C_N) for odd N >= 7, and Rankin exponent 1/ceil(log2 k) remain OPEN WORLDWIDE (0/2,000 grand Mega-Atlas problems retired). Conditional dyadic bridge is explicitly tagged REDUCTION_ONLY. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11 && sha256sum --strict -c CHECKSUMS.sha256 && lake build FrontierCrowns Solution && lake env leanchecker --fresh FrontierCrowns && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_all.py --tamper-test
```
