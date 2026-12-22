# Evidence & Falsification Dossier — `0TH-2026-047`

**Title:** Unconditional Pure-Kernel NoLine27, NoPlane76, and Three-Dimensional Midpoint-Reducible Torus Density Bounds: M((Z/9Z)^3) <= 222 and v_3 <= 74/243 < 25/81  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Finite Affine Geometry / Formal Verification  
**Version / Date:** `v2.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-torus-reducibility-v3 |
| Pinned Git Submodule | `repos/erdos142-torus-reducibility-v3` @ `d9b41003fc16f4e9c4a3ea6d2b0edaec1c5e8c83` |
| GitHub Release | https://github.com/0thernes/erdos142-torus-reducibility-v3/releases/tag/v2.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-047_erdos142-torus-reducibility-v3/main.pdf` |
| Frozen PDF SHA-256 | `846bfd7bcf0dc2f32599f63a538784e2a21a8cfcbd982d0f6a4ce59aed9d2672` |
| arXiv / Source Bundle SHA-256 | `be41006c09106c963f85484da519c6323e47ef828f740a43e4a4588412319398` |
| CI Verification Run | https://github.com/0thernes/erdos142-torus-reducibility-v3/actions/runs/51155061290 |
| Software Heritage SWHID | `swh:1:rev:d9b41003fc16f4e9c4a3ea6d2b0edaec1c5e8c83` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25242519 |

## Core Result

Upgrades v1.1.1 by discharging the sole remaining local hypothesis NoPlane76 unconditionally inside pure zero-Mathlib Lean 4.36.0 (69 tracked Lean files, zero C++20 or SAT trust), thereby establishing unconditionally inside Lean's kernel that NoLine27 holds, NoPlane76 holds, M((Z/9Z)^3) <= 222, and 243*|S| <= 74*(9m)^3 (v_3 <= 74/243 < 25/81) for every m >= 1, strictly improving Ciracioglu's 25/81 benchmark by 1/243.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.36.0 zero-Mathlib zero-bv_decide formalization (11 audited crown theorems in Solution.lean including unconditional NoLine27, NoPlane76, M((Z/9Z)^3) <= 222, and v_3 <= 74/243 < 25/81; 0 sorry, 0 admit, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; independent Ubuntu lake env leanchecker --fresh TorusReducible & Solution exit 0; 7/7 exact Python oracle)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 11 crown theorems in Solution.lean (including NoLine27, NoPlane76, M((Z/9Z)^3) <= 222, and v_3 <= 74/243 < 25/81) are 100% unconditionally verified inside pure zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, 0 sorry, 0 native_decide, leanchecker --fresh TorusReducible & Solution exit 0, Ubuntu CI #51155061290, 7/7 Python oracle). Zero external C++ or SAT hypotheses remain. Erdos Problem #142 remains strictly OPEN. Preprint not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-torus-reducibility-v3 && sha256sum --strict -c CHECKSUMS.sha256 && lake build TorusReducible Solution VerifyAxioms && lake env leanchecker --fresh TorusReducible && lake env leanchecker --fresh Solution && python3 scripts/oracle_verify.py
```
