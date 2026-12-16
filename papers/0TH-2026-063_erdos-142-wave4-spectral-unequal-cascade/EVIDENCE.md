# Evidence & Falsification Dossier — `0TH-2026-063`

**Title:** Wave 4 Spectral Unequal-Interval Cascade for Erdos Problem #142: Twelve Certified Global World Records for k = 9 and 22 <= k <= 32  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Cyclotomic Filtering / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade |
| Pinned Git Submodule | `repos/erdos-142-wave4-spectral-unequal-cascade` @ `1c0d3f958e341e1589c8dab9e5596e41d455d1a4` |
| GitHub Release | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-063_erdos-142-wave4-spectral-unequal-cascade/main.pdf` |
| Frozen PDF SHA-256 | `9127b1d732b6bcff4dcd64a2cfb33a01b065996bac4674ffa5c0d9d8956ad709` |
| arXiv / Source Bundle SHA-256 | `ce3e905b215953b6e8face518ffcb06876527604b85a8a2cc40c7ff93f9b2393` |
| CI Verification Run | https://github.com/0thernes/erdos-142-wave4-spectral-unequal-cascade/actions/runs/49821335342 |
| Software Heritage SWHID | `swh:1:snp:1ad64df6aae4d49bca929772aeb3540004b2c5da` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Establishes four zero-Mathlib Lean 4.35.0 theorems and twelve new world-record Rankin lower-bound constants for Erdos Problem #142: (1) universal D=2 quadratic 1/2-span dichotomy collapsing Lewis's quadratic threshold to linear k >= 2r (7.47x collapse at k=32, M=900 fixed); (2) Stage-1 D=1 unequal-interval all-kill laws (rho_1(9) = 23/30, rho_1(25..32) = 2033/2352..129141/148960); (3) exact octic (D=8) mod-16 SNF congruence breaking 1/256 below K(8,{2}) = 26 across k=22..25 (up to +11.87% at k=25); (4) shifted-endpoint [L_p, U_p) period-3 certificates (+5.99% vs 1/81 at k=32), yielding C_9 < 8.376154 (beating Lewis 8.544244) and C_22..C_32 from 12.136842 down to C_32 < 9.595394 (-52.02% vs O'Bryant 20.0).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 6 Palomar targets (35 audited declarations) kernel-verified across 6 checkers (lean, leanchecker --fresh, leanchecker-paranoid --fresh, con-leche, con-ron, Rust nanoda_bin: 2,434 decls) + live sorry-tamper rejection + dual zero-float Python Fraction verifiers (4,194,304 mod-16 words + 295,245 mod-3 words, 12/12 controls) + Ubuntu CI #49821335342 GREEN. Analytic Rankin digit-transfer composition is proved in paper/main.tex; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-wave4-spectral-unequal-cascade && python3 verify.py --controls && python3 verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
