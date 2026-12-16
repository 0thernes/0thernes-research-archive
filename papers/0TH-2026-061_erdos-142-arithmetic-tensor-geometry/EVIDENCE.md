# Evidence & Falsification Dossier — `0TH-2026-061`

**Title:** Arithmetic Tensor Geometry for Erdos Problem #142: k-Cycle Behrend Extraction, Two-Error Slice-Rank Rigidity, Adelic Smith CRT Dominance, Fontaine-Witt Powerful 3-AP Obstructions, and the Regular k-Gon Cut-Rank Law  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Arithmetic Tensor Geometry / Formal Verification  
**Version / Date:** `v1.0.1` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-arithmetic-tensor-geometry |
| Pinned Git Submodule | `repos/erdos-142-arithmetic-tensor-geometry` @ `0ca93203d6c91f8384ebb943539c5ff48e5ca103` |
| GitHub Release | https://github.com/0thernes/erdos-142-arithmetic-tensor-geometry/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-061_erdos-142-arithmetic-tensor-geometry/main.pdf` |
| Frozen PDF SHA-256 | `8d174da3b7c9eb40a1a27445224ace3e455ce49be94f84f293afece8bbcb2f94` |
| arXiv / Source Bundle SHA-256 | `14989299aeb60291efaa65ee9b8505723e29428e247850eef8b15fc5e1d14223` |
| CI Verification Run | https://github.com/0thernes/erdos-142-arithmetic-tensor-geometry/actions/runs/49767047736 |
| Software Heritage SWHID | `swh:1:snp:c2adfe7bab24c4bcf82fe4e419f047e94f34a0b2` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unconditionally formalizes 5 zero-Mathlib pillars bridging arithmetic tensor geometry to Erdos Problem #142: all-k cycle Behrend extraction (k>=3), two-error minor divisibility + all-s Hadamard/AM-GM rigidity & sharp rank-1 matrix/3-tensor impostors, cleared-integer adelic Smith comparison & multi-prime CRT dominance (M=15,105,1155), Fontaine two-layer jets + Witt-carry 3-APs + powerful 3-AP mod-4/mod-9 obstructions & certified zero gap 1<=d<=23, and the novel telescopic MDS cut-integrand yielding the regular k-gon 2*cos(pi/k) spectral law + finite-n Bose-Fermi duality.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 8 Palomar targets (54 audited theorems) kernel-verified by 6 checkers (lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, Rust nanoda_bin: 4,601 decls) + dual zero-float Python verifiers (16 controls). Zero external unrefereed preprints imported as axioms; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-arithmetic-tensor-geometry && python3 verify.py --controls && python3 verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
