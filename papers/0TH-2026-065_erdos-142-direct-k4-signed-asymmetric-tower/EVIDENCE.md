# Evidence & Falsification Dossier — `0TH-2026-065`

**Title:** A Direct k=4-Native Signed-Memory Torus Tower: Matching C_4 < 2.505332346 with a Machine-Checked Algebraic Core  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-direct-k4-signed-asymmetric-tower |
| Pinned Git Submodule | `repos/erdos-142-direct-k4-signed-asymmetric-tower` @ `43c44edf300d07d0b8b9856f6970a11a05b66903` |
| GitHub Release | https://github.com/0thernes/erdos-142-direct-k4-signed-asymmetric-tower/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-065_erdos-142-direct-k4-signed-asymmetric-tower/main.pdf` |
| Frozen PDF SHA-256 | `89c81a60417fcda3613d1accdf7d10a1cc9e21819e87af81762cfda7ee3c236b` |
| arXiv / Source Bundle SHA-256 | `3bce1aaa480164c6331db45865cc0d8b8e4742c1847a0f434062d6cb477bdd50` |
| CI Verification Run | https://github.com/0thernes/erdos-142-direct-k4-signed-asymmetric-tower/actions/runs/49830588801 |
| Software Heritage SWHID | `swh:1:snp:8f7d2b0d8da68855c82192cbcc6047ee9672dcb7` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Constructs a genuinely k=4-native 2D base block B_2^(4) = X_4 x (1/6, 1/2), X_4 = (0, 1/3) U (5/9, 7/9), with F_2(x,y) = f_4(x) + 20(y - 27/80)^2 < 1 admitting the odd-denominator 3-AP witness (1/9,2/9), (2/3,1/3), (2/9,4/9) on level set 89/320 while satisfying IsLatticeBlock4 2 + Property D_2, and lifts it via our signed-memory decoupled sigma-asymmetric tower to lambda_4 = 145,129,603/250,000,000 = 0.580518412 (C_4^direct < 2.505332346), matching inherited C_4 <= C_3 and beating Strijker's direct construction (2.50725).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 0 Classical.choice, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

The algebraic core (2D 5-pattern classification, IsLatticeBlock4 2, Property D_2, 3-AP witness, all 5 negative wrap pairs, 3 positive wrap gaps, signed-memory algebra, shifted-domain bound, 10-term atanh conversion) passes all 6 Lean 4.35.0 kernels strictly within [propext, Quot.sound] (0 Classical.choice, 2,061 Rust nanoda decls) + dual Python Fraction verifiers (14 controls). The lexicographic compactness lift (Theorem 3.2) and volume identity are paper proofs matching k=3; does not improve best known C_4; Erdos #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-direct-k4-signed-asymmetric-tower && python3 -I -B verify.py witness_k4_n49152.json --controls && python3 -I -B verify_independent.py witness_k4_n49152.json --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
