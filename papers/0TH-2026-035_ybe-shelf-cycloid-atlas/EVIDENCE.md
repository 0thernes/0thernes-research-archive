# Evidence & Falsification Dossier — `0TH-2026-035`

**Title:** The Yang-Baxter, Shelf, and Cycloid Equational Implication Atlas  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Yang-Baxter Algebra / Self-Distributive Algebra / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/ybe-shelf-cycloid-atlas |
| Pinned Git Submodule | `repos/ybe-shelf-cycloid-atlas` @ `f874b90363de6eed337370e4a73fd627099cc795` |
| GitHub Release | https://github.com/0thernes/ybe-shelf-cycloid-atlas/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-035_ybe-shelf-cycloid-atlas/Donahue_2026_ybe_shelf_cycloid_atlas.pdf` |
| Frozen PDF SHA-256 | `1d06fcf5875701a67a03bf7f0eca31c3775e9d33dba5a91e06fbbf3bd4aa17fa` |
| arXiv / Source Bundle SHA-256 | `d1b6ab1b8c310e1b1f4be024a6632eeedbb63dd7f282274bc6278abf47f981ba` |
| CI Verification Run | https://github.com/0thernes/ybe-shelf-cycloid-atlas/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726316/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Proves constructive choice-free Rump bijection and finite non-degeneracy on Fin n separated from infinite Z counterexample, derived-rack collapse, Gateva-Ivanova order-8 refutation, Hall-Zassenhaus order-81 non-medial witness, Laver table uniqueness for all N>=2, zero-axiom Shelf + E677 => E255, YBE 2-cocycle cohomology (H^2_YB != 0), and a 99.27%-resolved (37,356/37,632) three-universe Shelf/Rack/Cycloid Equational Implication Atlas with 1,871 cross-universe phase flips (276 pairs explicitly open).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 36 module files, 42,877 verified theorems, 100% zero Classical.choice strictly within [propext, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + live negative tamper gates)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 42,877 Lean 4.35.0 theorems (0 Classical.choice, 0 sorry) are checked across 6 independent kernels; 276 atlas pairs remain explicitly open; Moonlab/QGTL and QRNG null benchmark (p_Holm=0.634) are numerical/empirical outside Lean. Claims 0/2,000 external grand problems retired. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/ybe-shelf-cycloid-atlas && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
