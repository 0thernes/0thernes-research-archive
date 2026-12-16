# Evidence & Falsification Dossier — `0TH-2026-056`

**Title:** One Hundred Additional Zero-Overlap Frontier Discoveries (M001-M100) and Strictly Sharper Bounds (k=3, k=4, k>=5) for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Coding Theory / Spectral Graph Theory / Formal Verification  
**Version / Date:** `v1.1.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-next-100-frontiers-and-sharper-bounds |
| Pinned Git Submodule | `repos/erdos-142-next-100-frontiers-and-sharper-bounds` @ `ae53805bbe76e70f3122d3d73e9cc0876b4bfe4a` |
| GitHub Release | https://github.com/0thernes/erdos-142-next-100-frontiers-and-sharper-bounds/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-056_erdos-142-next-100-frontiers-and-sharper-bounds/Donahue_2026_Erdos142_Next100_ZeroOverlap_Frontiers.pdf` |
| Frozen PDF SHA-256 | `cbdb49e7ca79ec948344491ade4759d693759526120b6e684da95766ce8a6567` |
| arXiv / Source Bundle SHA-256 | `81f3843968a5ea806a4f521e1c4dcb02445a6659b6cbe79ba371ac3a7bd41060` |
| CI Verification Run | https://github.com/0thernes/erdos-142-next-100-frontiers-and-sharper-bounds/actions/runs/49720432210 |
| Software Heritage SWHID | `swh:1:snp:58cb5defac9005c9eefb74a338b83c4122bf38fc` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266886 |

## Core Result

Formalizes 100 zero-overlap theorems (M001-M100) across 10 orthogonal pillars plus 20 non-vacuity witnesses and 15 exact sharpness proofs: doubly-even [8,4,4] H_8 16x Behrend shell compression, Construction-A min norm min(p^2, d_min), doubled width-8 (k=4) and width-16 (k=5) annuli, five exact sharp record ceilings r_3(29)=11, r_4(26)=15, r_5(26)=18 (9/13<0.70), r_6(30)=23, r_7(44)=36 strictly beating Campaign 16 and Lasserre-2, Donoho-Stark Walsh uncertainty, 3D Loomis-Whitney, prime Cauchy-Davenport, universal all-d>=2 GL_d(F_2) Gowers U^d/U^{d+1} separation (<7/16), Ruzsa-Szemeredi (6,3), Expander Mixing Lemma, Green-Tao W-trick, exact W(3,2)=9, Folkman F(2;2)=9, Brauer B(3,2)=17, Canonical Ramsey CR(3)=9, EGZ multiplicativity, and Alon Combinatorial Nullstellensatz.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib, 100% choice-free Lean 4.35.0 (Palomar v0.4, 19/19 .lean files with module headers, zero-import lean/PalomarChallenge.lean + lean/PalomarSolution.lean, PASSED official PalomarSubmission@371b1027 mode:full mechanical preflight #49720432210 [0 err, 0 warn, con-ron 2,813 decls + nanoda], 5/5 ABI-compatible independent kernels, 4/4 live tamper gate, strictly [propext, Quot.sound])
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Formalizes 100 additional zero-overlap structural/finite theorems and exact record ceilings across k=3..7 (135 audited declarations strictly in [propext, Quot.sound]); does NOT resolve Erdos Problem #142 asymptotically (which remains OPEN for all k >= 3). Preprint (not peer reviewed); AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-next-100-frontiers-and-sharper-bounds/lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake comparator --config comparator.json
```
