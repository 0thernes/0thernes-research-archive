# Evidence & Falsification Dossier — `0TH-2026-046`

**Title:** Game-Proof Specification Theory, Bounded-Syntax Anti-Exploit Bounds, and the Fixed-Radix Oscillation Dichotomy for Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Specification Theory / Metamathematics  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-gameproof-oscillation |
| Pinned Git Submodule | `repos/erdos-142-gameproof-oscillation` @ `c1111ac180586c168c82d492820ccc3d15f11ad8` |
| GitHub Release | https://github.com/0thernes/erdos-142-gameproof-oscillation/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-046_erdos-142-gameproof-oscillation/GameProofSpec_Oscillation_Erdos142.pdf` |
| Frozen PDF SHA-256 | `7d9f916863ff1ce9982d3e632cbe0a7e0bf9e5f8eba481927068220a781c5b18` |
| arXiv / Source Bundle SHA-256 | `6ad59ed33ca1ec3ea72b2dedc2b5991b02f389bbb7499715127de3506feb219e` |
| CI Verification Run | https://github.com/0thernes/erdos-142-gameproof-oscillation/actions/runs/49553217445 |
| Software Heritage SWHID | `swh:1:snp:44e0c01324290f295f84afe6c334ba882f028f6e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25240338 |

## Core Result

Formalizes why naive existential specifications for Erdos Problem #142 are vacuously satisfiable (by f = r_k or finite lookup tables), proves completeness of bounded-AST syntax enumeration allExprsLe and a pigeonhole anti-exploit barrier defeating infinite families, verifies tiny-AST representability of classical asymptotics, and proves an exact discrete-dimension resonance/anti-resonance oscillation dichotomy showing fixed-radix literal asymptotics fail while log-scale asymptotics succeed.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib Palomar v0.4 formalization (8 Lean files, 18 VerifyAxioms declarations including 9 Solution.proof_* theorems and 9 AdversarialTests, 0 sorry, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; verified across 6/6 independent C++ and Rust kernels including nanoda_bin 4,644 decls plus 2/2 live tamper rejections, 14,625-check exact rational oracle, and live Ubuntu GitHub Actions CI)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains strictly OPEN; this work proves metamathematical specification-hardening and fixed-radix oscillation theorems governing how formal asymptotic targets for r_k(N) must be stated, without computing r_k(N). Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-gameproof-oscillation && lake build && lake env lean VerifyAxioms.lean && python verify_gameproof_oscillation.py
```
