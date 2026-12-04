# Evidence & Falsification Dossier — `0TH-2026-039`

**Title:** The Chiral Self-Distributive Equational Universe: Exhaustive 410x410 Finite-Shelf Atlas, 2-Adic Bad Laver Bounds, Yang-Baxter Bridges, and Finite-vs-Infinite Separation  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Universal Algebra / Self-Distributive Systems / Yang-Baxter Algebra / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/self-distributive-equational-frontier |
| Pinned Git Submodule | `repos/self-distributive-equational-frontier` @ `3f9f40ca9de0bd2bfd1da1ea864b229591a452fb` |
| GitHub Release | https://github.com/0thernes/self-distributive-equational-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-039_self-distributive-equational-frontier/Donahue_2026_Self_Distributive_Equational_Frontier.pdf` |
| Frozen PDF SHA-256 | `1c87b61e394f0ac3e2a2f594afba9126f08826e4e610fe585b5090551e9c676f` |
| arXiv / Source Bundle SHA-256 | `df9dded529877e40721e830c9c934e12cf1173aa2b2ca4696182483869c85900` |
| CI Verification Run | https://github.com/0thernes/self-distributive-equational-frontier/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726323/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Resolves 100% of the 410x410 = 168,100-pair chiral order-<=3 finite-shelf equational implication atlas (69,069 true, 99,031 false, 0 open, 104 equivalence classes, sharp minimal countermodel M_{48,9} at n=9), proves universal odd Bad Laver non-LD obstruction at (n-3,n-1,0) and 2-adic exact-LD tail transfer f(m*2^k) >= 2/m, zero-axiom Shelf/Rack/Quandle <-> QYBE and Guarnieri-Vendramin skew-left-brace bridges, generalized finite Jezek 3-triviality collapse, and zero-axiom LD + E677 => E255 + finite reduction.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 45 module files, 12,742 verified theorems strictly within [propext, Classical.choice, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 12,742 Lean 4.35.0 theorems are checked across 6 independent kernels; Dehornoy (1998) infinite separation is cited externally; unrestricted finite E677 => E255 and 4 infinite E371 pairs remain explicitly open; Moonlab/QGTL/QRNG are classical CPU demonstrations outside Lean. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/self-distributive-equational-frontier && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
