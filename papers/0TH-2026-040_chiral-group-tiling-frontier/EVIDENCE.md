# Evidence & Falsification Dossier — `0TH-2026-040`

**Title:** The Chiral Non-Abelian Tiling and Peter-Weyl Fuglede Frontier  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Group Theory / Non-Abelian Harmonic Analysis / Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/chiral-group-tiling-frontier |
| Pinned Git Submodule | `repos/chiral-group-tiling-frontier` @ `699214812591331af24e4a61e742debfd340ab8e` |
| GitHub Release | https://github.com/0thernes/chiral-group-tiling-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-040_chiral-group-tiling-frontier/Donahue_2026_Chiral_Group_Tiling_Frontier.pdf` |
| Frozen PDF SHA-256 | `aa5152f19e41012e3d6623b21914d1866114714eeb442975dc86572fb2eb407a` |
| arXiv / Source Bundle SHA-256 | `48d880e378ac1b8f85e392710d1a720c50fd1ca030f6897e95cf9eec299ce2c2` |
| CI Verification Run | https://github.com/0thernes/chiral-group-tiling-frontier/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726325/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Classifies all 24 non-abelian finite groups of order <=21 into exactly 9 ambidextrous and 15 chirally broken groups (169,638 subsets checked), proves complete Dihedral and Dicyclic dichotomies (D_n and Dic_n chirally broken iff n>=6), infinite odd-order Frobenius chirality on Z_p rtimes_r Z_q, unique-involution refutation in SL(2,3), zero-axiom odd-power conjugation half-tile self-commuting laws for Q_8 x Z_2 and Q_8 x Z_3, the A_4 rank-1 SO(3,Z) parity diode, exact Z[omega] verification of Tao's Z_3^5 / Q_8 / S_3 Peter-Weyl counterexamples, and the Pauli_16 quantum chiral orthogonality barrier.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 37 module files, 10,916 verified theorems strictly within [propext, Classical.choice, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10,916 Lean 4.35.0 theorems are checked across 6 independent kernels; Conjecture 5.3 (3-element ambidexterity across all finite non-abelian groups) remains explicitly OPEN; Moonlab/QGTL/QRNG demos lie outside Lean. Claims 0/2,000 external grand problems retired. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/chiral-group-tiling-frontier && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
