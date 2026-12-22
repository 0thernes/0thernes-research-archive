# Evidence & Falsification Dossier — `0TH-2026-067`

**Title:** Unconditional Composite-Torsion Decay, Pure-Kernel Extremal Certificates, All-Order Gowers Monotonicity, and Retargeted Theorems for the Erdos Problem #142 Battlespace Campaign (v57.0)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Extremal Combinatorics  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v57 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v57` @ `553551f1ac98ee1f777f0345c4d4c60b858f4491` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v57/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-067_erdos-142-battlespace-campaign-v57/main.pdf` |
| Frozen PDF SHA-256 | `86ff0447d417d646a98e02af69859b7c8db4f06acd76b7264026c4a709d73b32` |
| arXiv / Source Bundle SHA-256 | `69c2fab799196b983341741ca6e0fd9cb92351453e8951a7498f446449be0850` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v57/actions/runs/51047773547 |
| Software Heritage SWHID | `swh:1:rev:553551f1ac98ee1f777f0345c4d4c60b858f4491` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 campaign suite (11 core modules, 8,087 lines, 277 theorems, 88 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], independent leanchecker --fresh exit 0, 12-trap OP-20 autonomous falsifier + live sorry tamper control) establishing: (1) unconditional exponential decay for proper 4-, 5-, and 6-AP-free subsets of (Z/6Z)^n, universal 3-AP decay in (Z/(3m)Z)^n, and exact (Z/4Z)^n -> (Z/8Z)^n coset transfer; (2) pure-kernel exact extremals r_4(F_5^2) = 11 (1,484-node cert), r_3(Heis_3(F_3)) = 9 (1,811-node cert), exact Erdos #160 h(12) = 3 and non-packing obstruction h(13) = 4 (117-node cert), plus verified lower bounds r_4^proper((Z/6Z)^2) >= 17 (exact = 17 via Python BnB), r_4^proper((Z/8Z)^2) >= 28, r_4(F_5^3) >= 42, r_4(Heis_3(F_5)) >= 42, r_5(F_7^2) >= 22, r_5(F_7^3) >= 107; (3) unconditional all-order Gowers U^s <= U^{s+1} monotonicity tower ((G_s)^2 <= N^s * G_{s+1} for all s >= 0, N >= 1); (4) exact F_7^r cubic tensor ratio arank/prank < 7/10, exact all-k P >= 2N - 1 no-wrap threshold (sharp at P = 2N - 3), safe-interior nil-Bohr 3rd-difference vanishing, and M03 quadratic-atom forced-closure obstruction; (5) a 5-point AST-safe audit of OpenAI [OAI26] Family 159 (4,774 files, 39/39 FixedDensity/ in cone, 55 double-log / 0 single-log hits) paired with unconditional double-log vs single-log quasipolynomial rate separation; and (6) sharpened, non-vacuous retargeted theorems for all 13 previously refuted Iteration 1-136 modules (including a 5-prime Ruzsa k=5 family).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `Campaign.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 11 core modules (277 theorems; 88 headline theorems audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound]) pass Lean 4.36.0 lake build (0 warnings, warningAsError=true, autoImplicit=false), independent lake env leanchecker --fresh Campaign (exit 0), 12/12 OP-20 exact-arithmetic Python falsification traps, AST-safe forbidden-token scan (0 violations), live negative sorry tamper rejection, and clean Ubuntu GitHub Actions CI run #51047773547. Conditional multi-round reductions (M03 Round-2+, OP-10, OP-11, OP-12, nil-Bohr halting) are explicitly labeled REDUCTION_ONLY with non-vacuity witnesses and do NOT discharge external analytic hypotheses. Erdos Problem #142 ($10K), integer r_4(N) vs Green-Tao (2017), integer r_k(N) (k >= 5) vs Leng-Sah-Sawhney (2024), and Singularities S1-S5 remain explicitly OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v57 && python3 -I -B scripts/autonomous_falsifier_loop.py && sha256sum -c SHA256SUMS
```
