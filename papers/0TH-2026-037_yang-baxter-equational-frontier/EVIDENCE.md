# Evidence & Falsification Dossier — `0TH-2026-037`

**Title:** BRAID-LATTICE: Characteristic-2 Rigidity, Unimodular SL_4(Z) Perfect-Tensor Yang-Baxter Gates, Birack 2-Cocycle Quantum Geometry, and a 144x144 Equational Implication Atlas  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Yang-Baxter Algebra / Quantum Information Theory / Birack Cohomology / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/yang-baxter-equational-frontier |
| Pinned Git Submodule | `repos/yang-baxter-equational-frontier` @ `6f277471f1efdde8cf2b154d870991184be8c156` |
| GitHub Release | https://github.com/0thernes/yang-baxter-equational-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-037_yang-baxter-equational-frontier/Donahue_2026_yang_baxter_equational_frontier.pdf` |
| Frozen PDF SHA-256 | `dd4437a40b85e1741a86d03996a350f4802223ccc631745b723fa73226bb01fe` |
| arXiv / Source Bundle SHA-256 | `5abf1d402bc967615c6e716ff879e28c8f7590a828c6b4aae99d05057034c504` |
| CI Verification Run | https://github.com/0thernes/yang-baxter-equational-frontier/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726320/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Proves exact combinatorial characterizations of dual-unitary and 2-unitary SYBA gates, Characteristic-2 Rigidity (every involutive block-linear 2-unitary SYBA in GL_4(R) over any commutative ring R forces 1+1=0), unimodular SL_4(Z) universal ring families M_ord6 and M_fib yielding AME(4,m^2) gates of exact braid order lcm(2,m) for all m>=2, rank-2 birack 2-cocycle torus with flat QGT (det g = 1/32, Omega_12 = 0), and 20,258 individually named theorems across the 144x144 SYBA equational atlas (334 pairs open).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 56 module files, 25,847 verified theorems strictly within [propext, Classical.choice, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 25,847 Lean 4.35.0 theorems are verified across 6 independent kernels; 334 atlas pairs and general prime-power GL_4(F_q) census formula N(q)=q(q-1)^4(q+1) remain explicitly open; CaDiCaL SAT, Eshkol AD, and Moonlab WASM lie outside Lean. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/yang-baxter-equational-frontier && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
