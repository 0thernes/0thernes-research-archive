# Evidence & Falsification Dossier — `0TH-2026-090`

**Title:** Coset-Derangement Asymmetric Slice Rank on (Z/6Z)^n, Exact Composite Extremals, and All-k All-Slot Generalized von Neumann in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-coset-derangement-z6-and-allk-gvn |
| Pinned Git Submodule | `repos/erdos-142-coset-derangement-z6-and-allk-gvn` @ `c6b1454041d167a69174c479bacafd677c41d177` |
| GitHub Release | https://github.com/0thernes/erdos-142-coset-derangement-z6-and-allk-gvn/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-090_erdos-142-coset-derangement-z6-and-allk-gvn/Donahue_2026_coset_derangement_z6_and_allk_gvn.pdf` |
| Frozen PDF SHA-256 | `78c44ddc0e11bf26f44899acddedced39b8d2987fc9632eca2519daab26ab659` |
| arXiv / Source Bundle SHA-256 | `76a0a4b7e71c02de200fa95ad3c176379f71bb8639cc7b4f23cd8fc0c2cfc26c` |
| CI Verification Run | https://github.com/0thernes/erdos-142-coset-derangement-z6-and-allk-gvn/actions/runs/51286895554 |
| Software Heritage SWHID | `swh:1:snp:3234b19ccddf91fa41388ca8c561740305cd75ab` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (11 files [10 proof], 7,874 lines [7,703 proof], 354 decls / 252 theorems [239 public], 19/19 audited Challenge/Solution targets strictly within [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & CosetDerangementZ6 exit 0 in CI #51286895554, AST-audited zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, 8-page 0-warning 0-overfull AMS-LaTeX preprint) across three pillars: (1) Coset-derangement asymmetric slice-rank method giving completely elementary, explicit-for-all-n>=1 exponential upper bounds r_4((Z/6Z)^n) <= 4*5.62^n + 3^n <= 5*5.62^n (continuous opt 5.6176^n, >+31.6% faster decay than Pach-Palincza 2022 5.709^n) and r_5((Z/6Z)^n) <= 4*5.70^n + 3^n <= 5*5.70^n (continuous opt 5.6939^n), both strictly beating Pach-Palincza 5.709^n without regularity or Fox-Lovasz arithmetic triangle removal, plus elementary r_6((Z/6Z)^n) <= 5*5.75^n, unbalanced Fin M x F_3^n (2.81^n, 2.85^n), all composite moduli (Z/6tZ)^n (t>=1), arbitrary non-abelian finite groups G x F_3^n with 2-torsion coset blocks (instantiated on S_3), and odd-step 3-AP-free subsets of F_2^n x F_p^n (9.20^n < 10^n at p=5, 12.80^n < 14^n at p=7); (2) Universal Complement-Cap lower bound r_4((Z/6Z)^n) >= (2^n - 2)|C| + 3^n giving r_4((Z/6Z)^3) >= 81 > 72, universal two-fiber pigeonhole bound |F_r| + |F_s| <= 3^n + 1 and single-superhalf-fiber rigidity, exact 1D extremals (4,4,5), one-line LP-dual proof (3s <= 16 + L_2(s)) of Pach-Palincza Thm 1.2 r_6((Z/6Z)^2) = 25, and new exact composite extremal r_5((Z/6Z)^2) = 19 (completing strict chain 17 < 19 < 25 alongside 0TH-2026-068 r_4((Z/6Z)^2) = 17); (3) Self-contained zero-Mathlib constructive all-k, all-slot Generalized von Neumann inequality over Z/NZ for arbitrary target slot i : Fin (m+1) (lifting the last-slot restriction of 0TH-2026-068), universal all-k k-AP indicator telescoping and Gowers U^{k-1} lower bound for k-AP-free sets, and explicit k=5 coprime-6 and prime p>=7 corollaries (with non-vacuous witnesses at p=7 and composite N=25).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files [10 proof files], 7,874 lines [7,703 proof lines], 354 declarations / 252 theorems [239 public], 19/19 audited Challenge/Solution targets strictly within [propext, Classical.choice, Quot.sound] with 1 zero-axiom target, Ubuntu lake env leanchecker --fresh Solution & CosetDerangementZ6 exit 0)
- **Library Entry Point:** `CosetDerangementZ6.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 proof files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; Challenge.lean and Solution.lean match token-for-token across all 19 targets; VerifyAxioms.lean audits all 19/19 targets strictly within [propext, Classical.choice, Quot.sound] (target_strict_improvement_pach_palincza uses 0 axioms); Ubuntu CI #51286895554 passes lake build, VerifyAxioms.lean, lake env leanchecker --fresh Solution & CosetDerangementZ6, sha256sum -c CHECKSUMS.sha256, and AST zero-float zero-ast.Div Python oracle with live Lean kernel rejection of 2+2=5; Software Heritage minted permanent snapshot swh:1:snp:3234b19ccddf91fa41388ca8c561740305cd75ab. Prior work credited explicitly: Pach-Palincza (2022) for 5.709^n and r_6((Z/6Z)^2)=25, Elsholtz-Pach (2020) for 2.756^n and cap lower bounds, Tao (2016) & Ellenberg-Gijswijt (2017) for slice rank, Gowers (2001) for GvN, and 0TH-2026-068 (CampaignV58) for r_4((Z/6Z)^2)=17 and last-slot GvN. Erdos Problem #142 ($10,000), r_4(F_5^n) = o(5^n), exact asymptotic exponents of r_k((Z/6Z)^n), and Gowers inverse theorems remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-coset-derangement-z6-and-allk-gvn && sha256sum -c CHECKSUMS.sha256 && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && lake env leanchecker --fresh CosetDerangementZ6 && python3 scripts/verify_coset_derangement.py --tamper-test
```
