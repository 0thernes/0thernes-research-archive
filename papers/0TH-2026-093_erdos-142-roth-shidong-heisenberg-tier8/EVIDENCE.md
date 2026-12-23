# Evidence & Falsification Dossier — `0TH-2026-093`

**Title:** Seven Zero-Mathlib Frontiers for Erdos Problem #142: Unconditional Integer Roth (1953), Shi-Dong Quartic ABBA Colorings, Pure-Nat Marton PFR Fibring, Heisenberg Phase Inversion, Tier-10 Rankin Domination (k=3..1024), Exact Saturation Phase Jumps, and Paley-Sarkozy (p<=701) & Odd-Cycle Shannon (C_101) Towers  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-roth-shidong-heisenberg-tier8 |
| Pinned Git Submodule | `repos/erdos-142-roth-shidong-heisenberg-tier8` @ `f2f52a0e76ddd99511950b6b5d5bf5f5031d51c8` |
| GitHub Release | https://github.com/0thernes/erdos-142-roth-shidong-heisenberg-tier8/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-093_erdos-142-roth-shidong-heisenberg-tier8/Donahue_2026_erdos142_roth_shidong_heisenberg_tier8.pdf` |
| Frozen PDF SHA-256 | `84999f7dd4f77f712496c5716f4d9999e218b1ce5f2ce7911a38eadc96d88d61` |
| arXiv / Source Bundle SHA-256 | `004f9393ee0e7e5de5040ca17c5bbee605fba188c3a7d78b33eb0f3fab8370c7` |
| CI Verification Run | https://github.com/0thernes/erdos-142-roth-shidong-heisenberg-tier8/actions/runs/51312981083 |
| Software Heritage SWHID | `swh:1:snp:d7fc5a358751396e41855134633f9c89cf6c0af2` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (34 Lean files [33 proof], 16,252 lines [16,071 proof], 747 declarations / 515 theorems [401 public], 73/73 audited declarations strictly within [propext, Classical.choice, Quot.sound], 15/15 parallel Ubuntu CI #51312981083 GREEN with independent leanchecker --fresh replay across all 6 pillars + PaleyCore10 + all 13 PaleyP557..PaleyP701 primes + single-core leaf leanchecker, sha256sum -c CHECKSUMS.sha256, AST zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, 10-page 0-warning 0-overfull AMS-LaTeX monograph) across seven sovereign pillars: (1) unconditional zero-Mathlib Roth (1953) over Z via pure-rational dyadic-root Fourier engine (density increment alpha -> alpha + alpha^2/2400, explicit N_0(D)) plus all-p Kelley-Meka (2023) spectral positivity, Prop 2.5, and dense-fiber sifting; (2) first Lean 4 formalization of Shi-Dong (2026, arXiv:2607.20752) cubic-norm quartic ABBA p-coloring on F_p^4 and 125p-coloring on [0, p^4) (all primes p >= 5), 3-bucket Behrend 5-pattern theorem, explicit base-13 AABB/ABAB sphere obstructions, and cyclic all-t Erdos #160 towers h(29^t)<=8^t & h(31^t)<=8^t; (3) zero-log pure-Nat Shannon information theory (cleared-integer Gibbs/KL non-negativity, strong submodularity, data processing), Tao/GGMT entropic Ruzsa triangle, 4-variable GGMT Marton fibring submodularity on (F_2^n)^4, combinatorial-to-entropic bridge, and sharp F_2^n Freiman 3/2 subgroup closure; (4) universal all-odd-prime Heisenberg pencil bound r_3^prog(Heis_3(F_p)) <= max(p^2, (p+1)R - 2p) + quadratic-graph lower bound >= p^2, exact r_3^prog(Heis_3(F_5))=25 (independently corroborating 0TH-2026-091), discovery and proof of strict non-abelian phase inversion 16 <= r_3^eq(Heis_3(F_5)) <= 24 < 25 (reversing Heis_3(F_3) 9 < 10), exact r_3(F_7^2)=10, and order-343 bracket 49 <= r_3^prog(Heis_3(F_7)) <= 66; (5) sharpened pure-integer log-bracket constant prod5Sharp = 8260484960/699502230 < 11.810 (>86.71x beat over classical 1024 for all tiers n>=6), sharpened Tier-9 (C_k<87.705, C_512<81.204, refining 0TH-2026-089), world-first Tier-10 across all 512 new lengths k=513..1024 (C_k<144.820, C_1024<135.122 -> 1,022/1,022 consecutive lengths k=3..1024), and explicit D=128 (3^64) & D=256 (3^128) separating half-spaces; (6) fifteen pure-kernel exact saturation closures s_3(17..24)={5,6..6} and s_4(15..21)={7,7,8..8} certifying strict phase jumps s_3(17)<s_3(18) and s_4(16)<s_4(17); and (7) twelve new consecutive exact Paley-Sarkozy closures 569<=p<=701 (independently cross-checking 0TH-2026-089 p=557:11 and extending the unbroken fleet wall from 48 to 60 primes, including first-ever pure-kernel omega(P_613)=12) plus eight new D=8 odd-cycle Shannon capacity records C_87..C_101 (cross-checking 0TH-2026-089 C_85 and extending the fleet chain from 31 to 39 records, breaking C_101 with alpha(C_101^8) >= 41,449,130,805,518, Theta(C_101) >= 50.372027115450).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 34 Lean files [33 proof + Challenge.lean], 16,252 lines [16,071 proof lines], 747 declarations / 515 theorems [401 public], 73/73 audited headline declarations strictly within [propext, Classical.choice, Quot.sound] with 8 zero-Classical.choice declarations, 15-job parallel Ubuntu CI #51312981083 passing leanchecker --fresh on all 6 pillars + PaleyCore10 + all 13 PaleyP557..PaleyP701 primes plus single-core leaf leanchecker on BatchA..D/Paley701AndShannonC101/Challenge/Solution/VerifyAxioms)
- **Library Entry Point:** `RothFrontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 33 proof files (+ Challenge.lean) compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; VerifyAxioms.lean audits all 73/73 declarations strictly within [propext, Classical.choice, Quot.sound] (8 use zero Classical.choice); 15-job parallel Ubuntu CI #51312981083 passes sha256sum -c CHECKSUMS.sha256, lake build, leanchecker --fresh on all 6 pillars + PaleyCore10 + all 13 PaleyP557..PaleyP701 primes, taskset -c 0 leaf leanchecker on BatchA..D/Paley701AndShannonC101/Challenge/Solution/VerifyAxioms, 73/73 axiom audit, and AST zero-float zero-ast.Div Python oracle with live Lean kernel rejection of 1=2 and sorry; Software Heritage minted permanent snapshot swh:1:snp:d7fc5a358751396e41855134633f9c89cf6c0af2. Prior and sibling work credited explicitly with zero double-counting: Roth (1953), Rankin (1961), O'Bryant (2011), Kelley-Meka (2023), GGMT (2023), Shi-Dong (2026, arXiv:2607.20752), Zach Hunter (sharper non-cyclic Erdos #160), 0TH-2026-086/088/091 (parallel zero-Mathlib Roth/Regularity/Erdos #160 h(N)<=N^(1/4+eps) and concurrent exact r_3^prog(Heis_3(F_5))=25), 0TH-2026-085 (Heis_3(F_3) 9<10), and 0TH-2026-089 (initial Tier-9 <87.7052, 48th Paley prime p=557, and 31st Shannon record C_85). Erdos Problem #142 ($10,000), Kelley-Meka integer Bohr-set exponent 1/12, full GGMT PFR C<=12 loop, Rankin exponent 1/ceil(log_2 k), full Erdos #160 asymptotic order, exact r_3^eq(Heis_3(F_5)) in [16,24], exact r_3^prog(Heis_3(F_7)) in [49,66], exact Theta(C_n) (odd n>=7), and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-roth-shidong-heisenberg-tier8 && sha256sum -c CHECKSUMS.sha256 && lake build RothFrontier Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && python3 scripts/verify_roth_frontier.py --tamper-test
```
