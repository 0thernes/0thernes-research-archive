# Evidence & Falsification Dossier — `0TH-2026-032`

**Title:** Unbounded Reductivity in Quasi-Trivial Quandles, Orbit-Series Tree Recognizability, and the QOSC-4 Non-Circular Quadirectional Conduit Architecture  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Knot Theory / Quandle Algebra / Formal Verification / Quantum-Topological Waveguides  
**Version / Date:** `v1.0.0` (2026-12-03)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/quandle-orbit-conduit-frontier |
| Pinned Git Submodule | `repos/quandle-orbit-conduit-frontier` @ `60e2135fa0c9074486d839fd8d5c3f196309de3c` |
| GitHub Release | https://github.com/0thernes/quandle-orbit-conduit-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-032_quandle-orbit-conduit-frontier/Donahue_2026_Quandle_Orbit_Conduit_Frontier.pdf` |
| Frozen PDF SHA-256 | `fe532bafd717a49bb82cae6de498d979e48ff019e162300fe763f4c356406499` |
| arXiv / Source Bundle SHA-256 | `810b555ae2e05696c46201eb7239234130966015b3dd1bc552ef7695c0d1719b` |
| CI Verification Run | https://github.com/0thernes/quandle-orbit-conduit-frontier/actions/runs/47294899348 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2724408/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Negative resolution of BCNW (2021) Q5.25 Part 2 for all d>=2 via Q_d in Conj(UT_d(F_2)); complete resolution of LNY (2026) Conjecture 1 for all trees of height<=2 plus minimal height-3 twins Q6A/Q6B and honest reduction for height>=3; exact YBE/2-cocycle/quadirectional/geometry bounds in 6/6 Lean 4.35.0 kernels, 9 languages, OEIS A181769 n=1..7 census, watertight STL CAD, and 3x1000 hardening.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 139 theorems, 45/45 VerifyAxioms strictly in [propext, Classical.choice, Quot.sound], Tracks 2B/3/4 Classical.choice-free)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 139 Lean 4.35.0 theorems kernel-checked across 6/6 kernels (Tracks 2B/3/4 choice-free); general height>=3 LNY Conjecture 1 and BCNW Q5.25 Part 1 remain open; Helmholtz PDE, Moonlab WASM, QGTL, QRNG, and preregistered benchmark are classical numerical simulations. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/quandle-orbit-conduit-frontier && just verify && just harden && just audit
```
