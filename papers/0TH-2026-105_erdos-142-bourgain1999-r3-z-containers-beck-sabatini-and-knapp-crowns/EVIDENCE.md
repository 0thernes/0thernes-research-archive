# Evidence & Falsification Dossier — `0TH-2026-105`

**Title:** Wave-7 Apex Frontiers for Erdos Problem #142 in Zero-Mathlib Lean 4: Bourgain (1999) over Z, BMS and Deferred Containers, Biased Beck Games, Sabatini Non-Abelian Transfer, F_p^5 Quadrics, and Odd-Cycle Shannon Capacity  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.1` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns |
| Pinned Git Submodule | `repos/erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns` @ `1e73b10c2d7a7a2de42cbed327337ae2b77ea6d7` |
| GitHub Release | https://github.com/0thernes/erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-105_erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns/Donahue_2026_Wave7Apex_Bourgain1999_Containers_Beck_Sabatini_Shannon.pdf` |
| Frozen PDF SHA-256 | `bb715905202aaccce3e1907457b46109e97067dc3b54995d14341eac6f3ee4eb` |
| arXiv / Source Bundle SHA-256 | `ba911ef863e66fb67e49d873eb0fa41c3759d61d6c1d5c420c1885eb9180659b` |
| CI Verification Run | https://github.com/0thernes/erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns/actions/runs/51460649747 |
| Software Heritage SWHID | `swh:1:snp:94b9f96a8ec44d90f86301d90927c232859d4b96` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar Wave-7 Apex suite (15 Lean files, 19,031 lines, 468 proved theorems/lemmas, 679 declarations, 10 Palomar Challenge/Solution targets, 77/77 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 3 zero-axiom theorems, 5 non-vacuity witnesses + 5 adversarial controls, Ubuntu CI #51460649747 SUCCESS, DigiCert RFC 3161 TSA 6a023838, SWH swh:1:snp:94b9f96a, 7-page 0-warning Tectonic AMS-LaTeX monograph) uniting five orthogonal pillars surrounding Erdos Problem #142 (R360-R364): (1) world-first zero-Mathlib, zero-Real/zero-Complex unconditional proof of Bourgain (1999, GAFA) r_3(N) <= C N sqrt(log log N / log N) over Z via exact Q[i] rational DFT and regular Bohr sets (explicit |A|^2 log_2 N <= 2^30 N^2 (log_2(2N/max(|A|,1)) + 1) and cube-root corollary |A|^3 log_2 N <= 2^31 N^3); (2) deterministic Balogh-Morris-Samotij (2015) 3-uniform hypergraph container theorem instantiated on integer 3-APs (D_2 <= 3), Tianchi Yang (arXiv:2611.39808) deferred-constraint container counting with strict pure-kernel 42 < 48 witness at N=5, Cameron-Erdos odd-subset lower bound, and pure-kernel exact F_3(1..12) = (2,4,7,13,23,40,65,106,169,278,443,705); (3) two-sided Beck (1982) biased (1:b) Maker-Breaker positional games (0-axiom exclusivity, cleared-denominator biased Erdos-Selfridge, codegree-controlled Beck Maker-win, all-k k-AP scaling) plus NEW pure-kernel exact (1:2) 3-AP Maker-first threshold M_MF^(1:2)(3) = 13 (120-state / 353-edge NatBST DAG at N=12, 155-state at N=13); (4) Sabatini (arXiv:2611.14464) non-abelian subgroup-coset & central-subgroup r_3 transfers, universal finite nilpotent self-centralizing theorem C_G(A) = A & conjugation order bound |G| <= |A|*|A|^{|S|}, 0-axiom class-2 commutator bilinearity, all-modulus Heis_3(Z/mZ) transfer, plus NEW pure-kernel complete order-8 3-way separation r_3^{prog,all}(D_8)=2 < r_3^{prog,all}(Z/8Z)=3 < r_3^{prog,all}(Q_8)=4, eq,dist excess 4 < 6 = 6, Q_8 convention collapse 2 < 4, and S_3 profile (2,4,2,4); and (5) Hiep Han (arXiv:2612.35167) F_p^5 hyperbolic paraboloid exact all-frequency optimal Fourier flatness, exact 3-AP count p^4(p^3+p^2-p), exact additive energy p^11+p^8-p^7, hyperbolic cone quadric |Lambda_Q|=p^4, unconditional Knapp deletion cap |A| <= p^4 - p^3 floor(p/3), universal all-odd Hales D=2 & D=8 packings, NEW closed-form all-t>=1 infinite D=8 family n=16t+5 strictly beating Hales, and 6 brand-new consecutive pure-kernel D=8 records C_103..C_113 crossing 102 Trillion at C_113 (102,015,635,877,841, Theta >= 56.374583022458).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 15 Lean files, 19,031 lines, 468 proved theorems/lemmas, 679 declarations, 10 Palomar Challenge/Solution targets, 77/77 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 3 zero-axiom theorems, Ubuntu CI #51460649747 SUCCESS passing lake build Wave7Apex Challenge Solution VerifyAxioms + 77/77 audit_lean_suite.py & live Lean negative tamper rejection + check_readme_axioms.py + independent leanchecker --fresh Solution + 34/34 sha256sum -c CHECKSUMS.sha256 + AST zero-float zero-ast.Div Python oracle & 5/5 mutation tamper rejections)
- **Library Entry Point:** `Wave7Apex.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 15 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 maxHeartbeats, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 77/77 declarations strictly within [propext, Classical.choice, Quot.sound] (3 zero-axiom theorems); Ubuntu CI #51460649747 passes lake build, audit_lean_suite.py (+ live Lean kernel tamper rejection), check_readme_axioms.py, independent leanchecker --fresh Solution, 34/34 sha256sum -c CHECKSUMS.sha256, and AST zero-float zero-ast.Div Python oracle + 5/5 mutation tamper rejections; DigiCert RFC 3161 TSA 6a023838 and permanent Software Heritage snapshot swh:1:snp:94b9f96a8ec44d90f86301d90927c232859d4b96 (doi: null, no external DOI minted). Scope boundaries: Kelley-Meka quasipolynomial r_3(N) over Z, asymptotic container/biased-game/non-abelian/Shannon-capacity constants, and Erdos Problem #142 ($10,000) remain OPEN WORLDWIDE. On C_103, C_107, C_111 (n = 3 mod 4), both cyclic-quotient and sharper Hales D=8 packings are certified honestly without overclaim. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns && sha256sum -c CHECKSUMS.sha256 && lake build Wave7Apex Challenge Solution VerifyAxioms && lake env leanchecker --fresh Solution && python3 scripts/audit_lean_suite.py && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave7_apex.py --tamper-test
```
