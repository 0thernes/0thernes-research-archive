# Evidence & Falsification Dossier — `0TH-2026-089`

**Title:** Zero-Mathlib Lean 4 Formalization of Kneser Addition, All-Prime Ellenberg-Gijswijt, Croot-Sisask L^(2m) Almost-Periodicity, Tier-9 Rankin Domination (k=3..512), Exact c_2(Z/8Z)=26, Paley-Sarkozy through p=557, and Infinite D=8 Odd-Cycle Shannon Families  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-kneser-eg-all-tier-frontier |
| Pinned Git Submodule | `repos/erdos-142-kneser-eg-all-tier-frontier` @ `bf05a01fa29a0b7eb551cef33a040e6b6d0f0372` |
| GitHub Release | https://github.com/0thernes/erdos-142-kneser-eg-all-tier-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-089_erdos-142-kneser-eg-all-tier-frontier/Donahue_2026_erdos142_kneser_eg_all_tier_frontier.pdf` |
| Frozen PDF SHA-256 | `a343568de6d1a59bc787a27804b705e8ae5e8269ad3cabb81de00e446ad83540` |
| arXiv / Source Bundle SHA-256 | `eebe485fb27672acc9c0076243e1fc6181066d0970f1208c6b69ac3b160e1e27` |
| CI Verification Run | https://github.com/0thernes/erdos-142-kneser-eg-all-tier-frontier/actions/runs/51281630364 |
| Software Heritage SWHID | `swh:1:snp:da7389363094139ec1dab36108f13ea7e08fffa4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (14 files, 16,439 lines, 668 decls / 489 theorems [447 public], 33/33 audited declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution exit 0 in CI #51281630364, AST-audited zero-float zero-ast.Div Python oracle + live TamperFalse/TamperSorry rejection, 9-page 0-warning 0-overfull AMS-LaTeX paper): (1) First zero-Mathlib Kneser Addition Theorem on ALL finite abelian groups (DeVos 2013 convergent method; absent from Mathlib4), universal all-prime Cauchy-Davenport, F_2^n stabilizer dichotomy, and Freiman 3/2; (2) Independent Karam (Z/4Z)^n bound 175^n |A| <= 3*696^n, exact r_4((Z/4Z)^4) = 128, and NEW uniform extremal fiber rigidity forall u in F_2^4, |A_u| = 8; (3) All-Prime Ellenberg-Gijswijt & Tricolored Sum-Free via Gaussian-elimination-free Tao slice-rank over every prime F_p, uniform zero-float decay 78732^n |A|^3 <= 27*75449^n p^(3n) (< (0.986 p)^n), and sharp F_3 (2.756^n), F_5 (4.487^n), F_7 (6.224^n) bounds; (4) Universal all-m all-k Croot-Sisask L^(2m) Almost-Periodicity on every finite abelian group G + Kelley-Meka L^(2m) convolution energy Holder bridge; (5) NEW Tier-9 Rankin certificates (k=257..512, all 256 new lengths: C_k < 87.7052 gamma=1, C_512 < 81.2041 gamma=1/2 -> 510 consecutive explicit lengths k=3..512), unconditional 5-stage infinite-horizon n>=6 domination (< 1/86, < 1/173), and exact D=64/128 antipodal half-spaces; (6) WORLD-FIRST pure-kernel exact 2D corners c_2(Z/8Z) = 26 (involutive affine orbit-rank B&B, 3,273 nodes across 15 canonical orbits) + NEW 48th consecutive pure-kernel Paley-Sarkozy closure alpha(P_557) = 11 (first prime > 550, plus independent checks of 449..541 and c_3(Z/4Z) >= 42); (7) WORLD-FIRST unconditional forall j>=1->infty D=8 odd-cycle Shannon family C_{16j+13} strictly beating D=4^2 (M = m^2 + 12j^2 + 18j + 6), forall t>=4 D=4 C_{4t+1} family, NEW D=8 record C_85 (Theta(C_85) >= 42.371463282478, plus C_69, C_73, C_77), and complete zero-Mathlib Nat Fermat-Euler Four-Squares-in-AP Impossibility Theorem.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 14 Lean files [13 proof files], 16,439 lines [16,241 proof lines], 668 declarations / 489 theorems [447 public], 33/33 audited declarations [23 crowns + 10 non-vacuity/adversarial controls] strictly within [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution exit 0)
- **Library Entry Point:** `Frontier85.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 13 proof files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; VerifyAxioms.lean audits all 33/33 declarations strictly within [propext, Classical.choice, Quot.sound] (2 zero-axiom, 4 choice-free); Ubuntu CI #51281630364 passes both lean-kernel-audit (including leanchecker --fresh Solution and live TamperFalse/TamperSorry rejection) and oracle-and-checksums (sha256sum -c CHECKSUMS.sha256); Software Heritage minted permanent snapshot swh:1:snp:da7389363094139ec1dab36108f13ea7e08fffa4. Sibling archive papers are credited explicitly and never double-counted: 0TH-2026-085 (sharper Karam 5/2*3.97652^n & exact c_3(Z/4Z)=42), erdos142-z4-4-exact128-hadamard (initial exact r_4((Z/4Z)^4)=128), 0TH-2026-086 (Tier-8 k=129..256 & Paley 449/457/461), 0TH-2026-087 (C_63..C_81), and 0TH-2026-088 (Paley 509/521/541, C_47..C_83, L^2/L^4 Croot-Sisask). Erdos Problem #142 ($10,000), asymptotic r_3/r_4/r_k(N), Rankin's 1/ceil(log_2 k) exponent, exact Theta(C_n) (n>=7), and Singularities S1-S8 remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-kneser-eg-all-tier-frontier && sha256sum -c CHECKSUMS.sha256 && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && python3 scripts/verify_frontier85.py --tamper-test
```
