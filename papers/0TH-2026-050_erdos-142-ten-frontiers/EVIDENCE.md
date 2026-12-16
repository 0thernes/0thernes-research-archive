# Evidence & Falsification Dossier — `0TH-2026-050`

**Title:** Ten Frontiers Around Erdos Problem #142: Zero-Mathlib Lean 4 Formalizations of Four 2026 Preprints and 32-Step Cap-Set Capacity Bounds  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.2.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-ten-frontiers |
| Pinned Git Submodule | `repos/erdos-142-ten-frontiers` @ `f0c5ca6f2dbbc4b757a46b9703846c8321e270b8` |
| GitHub Release | https://github.com/0thernes/erdos-142-ten-frontiers/tree/f0c5ca6f2dbbc4b757a46b9703846c8321e270b8 |
| Frozen Archived PDF | `papers/0TH-2026-050_erdos-142-ten-frontiers/TenFrontiers_Capacity32_Paper.pdf` |
| Frozen PDF SHA-256 | `16879116c3842762404ae67c98c18bd9d865b1e56c37639af8e0e536541a71d1` |
| arXiv / Source Bundle SHA-256 | `not-applicable-companion-paper` |
| CI Verification Run | https://github.com/0thernes/erdos-142-ten-frontiers/actions |
| Software Heritage SWHID | `swh:1:snp:492072c6939a00fc5e64d215158c340290e53d88` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25240538 |
| Palomar Registry | [`PALOMAR-2026-12-07-000031`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000031) |

## Core Result

Machine-checks 6 Palomar-contract theorems from 4 2026 additive-combinatorics preprints (Sabatini Lemma 2.1 & class-2 Baer transfer, Csajbok-Nagy Theorem 1.2 for all m >= 1, Karingula-Lovett Theorem 3 maximal slice rank, Elsholtz-Roth Theorem 3.5 block induction & T3 comparison) in zero-Mathlib Lean 4 across 6 independent kernels, alongside the companion 32-step cap-set capacity package (Lambda > 2.22965686417 conditional on Lu filling).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Lean 4.36.0 Palomar v0.4 formalization (6 Palomar targets in PalomarSolution.lean covering Sabatini, Csajbok-Nagy, Karingula-Lovett, and Elsholtz-Roth + 6 companion modules; 0 sorry, 0 native_decide, strictly [propext, Classical.choice, Quot.sound]; verified across 6 independent kernels via live GREEN palomar-preflight workflow)
- **Library Entry Point:** `PalomarSolution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

The 6 Palomar targets formalize known 2026 preprint results rather than claiming new bounds; the companion capacity32 package lives outside lakefile.toml/comparator.json and depends on Lu alphabet/filling in written prose. Erdos Problem #142 remains strictly OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-ten-frontiers && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution
```
