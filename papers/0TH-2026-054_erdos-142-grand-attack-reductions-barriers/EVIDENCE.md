# Evidence & Falsification Dossier — `0TH-2026-054`

**Title:** Strategic Attack on Erdos Problem #142: Twelve Formalized Reductions, Higher-Order Barriers, and the Exact 2026 Open Frontier (A01-A12)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Analytic Number Theory / Formal Verification  
**Version / Date:** `v1.1.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-grand-attack-reductions-barriers |
| Pinned Git Submodule | `repos/erdos-142-grand-attack-reductions-barriers` @ `67e1d89c22bfb3e03c2a63557f15275ff737deaf` |
| GitHub Release | https://github.com/0thernes/erdos-142-grand-attack-reductions-barriers/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-054_erdos-142-grand-attack-reductions-barriers/Donahue_2026_Erdos142_Grand_Attack_Reductions_Barriers.pdf` |
| Frozen PDF SHA-256 | `d750b9e512974dbb77eb5f70c8263da3f65c3285945d4cb36f5640c965332dbe` |
| arXiv / Source Bundle SHA-256 | `5db64f6baa51c4ff7fe27a5decb527a218503f6d2bff4afd343580619fb5fa12` |
| CI Verification Run | https://github.com/0thernes/erdos-142-grand-attack-reductions-barriers/actions/runs/49720420527 |
| Software Heritage SWHID | `swh:1:snp:00451c54c13b9ae911930633a96d9f145f6efd20` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266875 |

## Core Result

Formalizes 12 exact quantitative reductions, lower bounds, and dead-end barriers across Erdos Problem #142 (A01-A12): Faulhaber 1/(q+1) wall vs geometric escape, Gowers U^2<=U^3 and all-n bent separation, constant-1 4-AP Generalized von Neumann on Z/NZ, Abel reciprocal bridge, double-invariant sphere-intersect-hyperplane Behrend compression, LP1 and universal all-k level-2 Lasserre (k-2)/(k-1) barriers, sharp off-diagonal energy floor, Ruzsa-Szemeredi reduction, base-p carry destruction, and hypergraph container bounds.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib, 100% choice-free Lean 4.35.0 (Palomar v0.4, 12/12 .lean files with module headers, zero-import lean/PalomarChallenge.lean + lean/PalomarSolution.lean, PASSED official PalomarSubmission@371b1027 mode:full mechanical preflight #49720420527 [0 err, 0 warn, con-ron 1,772 decls + nanoda], 5/5 ABI-compatible independent kernels, 4/4 live tamper gate, strictly [propext, Quot.sound])
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Formalizes 12 structural reductions and barriers (34 audited declarations strictly in [propext, Quot.sound]); does NOT resolve Erdos Problem #142 asymptotically (which remains OPEN for all k >= 3). Preprint (not peer reviewed); AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-grand-attack-reductions-barriers/lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake comparator --config comparator.json
```
