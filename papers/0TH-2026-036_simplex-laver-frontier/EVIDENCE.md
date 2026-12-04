# Evidence & Falsification Dossier — `0TH-2026-036`

**Title:** The Self-Distributive and Higher-Simplex Frontier: A Machine-Checked Equational Atlas, Laver Power-of-Two Rigidity, Order-3 Pentagon Classification Erratum, and Universal Sub-Haar Rack Entanglement Barrier  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Self-Distributive Algebra / Higher-Simplex Equations / Quantum Entanglement / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/simplex-laver-frontier |
| Pinned Git Submodule | `repos/simplex-laver-frontier` @ `f057fc5b3d52356b8070df6ed52ae6a37e8444ad` |
| GitHub Release | https://github.com/0thernes/simplex-laver-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-036_simplex-laver-frontier/Donahue_2026_simplex_laver_frontier.pdf` |
| Frozen PDF SHA-256 | `b71784e1929c11ef1543a670ff97d85d5b29a7bbdc4280227974cc9c854812f9` |
| arXiv / Source Bundle SHA-256 | `4766f7473b4dc83bde2f8651dfe8f47c7af04f8bcaeea855e7bf1d1908fa34f5` |
| CI Verification Run | https://github.com/0thernes/simplex-laver-frontier/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726317/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Establishes: (1) 100%-resolved 158-law Left-Distributive Equational Atlas (24,806 pairs, 0 open); (2) Laver tower uniqueness, Universal Power-of-Two Rigidity (finite cyclic-shift LD algebra exists iff m=2^n), and exact biconditional reduction LaverPeriodConjecture <-> H_InfinitelyManyMidpointTraps; (3) Published Literature Erratum correcting Mazzotta (2020 App. B; 2025 Comm. Math. 33(3) §1) across all 3^18 = 387,420,489 order-3 maps to exact 198 non-isomorphic (1,115 labeled) Pentagon solutions instead of 202; and (4) the Universal Sub-Haar Rack Entanglement Barrier e_p(U_{R_*}) < (d-1)^2/(d^2+1) for all d>=2, shattered constructively by an infinite AME(4,4^m) 2-unitary braided YBE family.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 53 module files, 28,715 verified theorems strictly within [propext, Classical.choice, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 28,715 Lean 4.35.0 theorems are verified across 6 independent kernels; the parent Laver Period Conjecture remains OPEN in ZFC (only the biconditional reduction is proved); A_10..A_14 periods and d=4 OLS scan are certificate-checked across C11/Rust/Zig/ASM; Moonlab/QGTL/QRNG are numerical_approximation. Claims 0/2,000 external grand problems retired. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/simplex-laver-frontier && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
