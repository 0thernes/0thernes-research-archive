# Evidence & Falsification Dossier — `0TH-2026-055`

**Title:** One Hundred Machine-Checked Frontier Discoveries (N001-N100) and Winning Fronts A01-A05 for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Analytic Number Theory / Formal Verification  
**Version / Date:** `v1.1.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-100-new-frontier-discoveries |
| Pinned Git Submodule | `repos/erdos-142-100-new-frontier-discoveries` @ `a35721932caa7b8fd4e7abddc54c3094b082cdc7` |
| GitHub Release | https://github.com/0thernes/erdos-142-100-new-frontier-discoveries/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-055_erdos-142-100-new-frontier-discoveries/Donahue_2026_Erdos142_100_New_Frontier_Discoveries.pdf` |
| Frozen PDF SHA-256 | `8df0932f88e1a3871f2a0a1ed4809d91327c63ba5040f3a06dc8f441f94097c7` |
| arXiv / Source Bundle SHA-256 | `aedd33b78fa3a17f953470d6bc83b0b18f04be735b6d3ef12420f8a837f0d288` |
| CI Verification Run | https://github.com/0thernes/erdos-142-100-new-frontier-discoveries/actions/runs/49720426425 |
| Software Heritage SWHID | `swh:1:snp:5cc095d3c28774d1e7d2613c078d63616b35e266` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266879 |

## Core Result

Formalizes 100 theorems (N001-N100) across 10 pillars plus 20 non-vacuity witnesses and 15 adversarial sharpness proofs: Raghavan March 2026 q=5 sifting wall, cubic-phase exponential U^3/U^4 separation on F_2^{3n}, constant-1 5-AP Generalized von Neumann, 8x centered zero-sum hyperplane Behrend compression, sharp width-4 (k=4) and width-2m^2 (k=2m+1) annuli, exact ceilings r_3(19)<=8, r_4(16)<=10, r_5(22)<=16, Ellenberg-Gijswijt n=4 threshold (45<81), and universal Sarkozy C_5 2/5 ceiling.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib, 100% choice-free Lean 4.35.0 (Palomar v0.4, 19/19 .lean files with module headers, zero-import lean/PalomarChallenge.lean + lean/PalomarSolution.lean, PASSED official PalomarSubmission@371b1027 mode:full mechanical preflight #49720426425 [0 err, 0 warn, con-ron 2,158 decls + nanoda], 5/5 ABI-compatible independent kernels, 4/4 live tamper gate, strictly [propext, Quot.sound])
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Formalizes 100 discrete/structural theorems and finite window ceilings (135 audited declarations strictly in [propext, Quot.sound]); does NOT resolve Erdos Problem #142 asymptotically (which remains OPEN for all k >= 3). Preprint (not peer reviewed); AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-100-new-frontier-discoveries/lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake comparator --config comparator.json
```
