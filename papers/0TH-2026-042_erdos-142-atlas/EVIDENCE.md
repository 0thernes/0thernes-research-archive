# Evidence & Falsification Dossier — `0TH-2026-042`

**Title:** Erdős #142 Atlas (Edition 11.0): All-n Degree-6 SoS Cap-Set N^{3/4} Barrier, Exact Higher-k Sherali–Adams Limits, and Unified Multi-Kernel Frontier Suite  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Convex Optimization / Formal Verification  
**Version / Date:** `v0.23.0` (2026-12-07)  
**Status:** Working research atlas & preprint suite (not peer reviewed; AI-assisted under human direction; Lean 4.35.0 & 3-OS CI verified)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Pinned Git Submodule | `repos/erdos-142-atlas` @ `1cfd1c5efd17fc690b7bfdb5cf184b69719ec48f` |
| GitHub Release | https://github.com/0thernes/erdos-142-atlas/releases/tag/v0.23.0 |
| Frozen Archived PDF | `papers/0TH-2026-042_erdos-142-atlas/E142-P1-Main-White-Paper.pdf` |
| Frozen PDF SHA-256 | `3b9b5d99a7347f72488642584b37ac4db827c9078329b4dfeabb2524376346fe` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-atlas/actions/runs/47918224038 |
| Software Heritage SWHID | `swh:1:snp:264aab6cdd5c6fa554c6155451f038bf4f0532f4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Edition 11.0 (v0.23.0) of the Erdős #142 Atlas integrates 768 findings, 282 bounds, a 5-paper white-paper suite (E142-P1..P5, 61/61 Git-blob appendix digests verified), a 10-format A24 academic pack (111-page PDF, 18/18 checks pass), 21 single-topic journal preprints (Papers 1-20 incl. 2a/2b), and 551 proved-tier zero-Mathlib Lean 4.35.0 files (12,328 proved theorems, 0 sorries, 0 custom axioms). Headline v0.23.0 theorems prove unconditionally for every n in N that Order-3 Lasserre / Degree-6 SoS satisfies L_3^+(Cap(F_3^n)) >= (1/698)*3^{3n/4} and for all n >= 28 satisfies L_3^+(Cap(F_3^n)) >= (1/13)*3^{3n/4} > 3^{2n/3} = N^{2/3} (base 3^{3/4} ~= 2.279507 exceeding ZeHua Lu's 2.2292^n while remaining strictly below Ellenberg-Gijswijt's 2.756^n), alongside exact all-k complete-hypergraph and prime-cyclic (p = k+2) Round-2 Sherali-Adams laws and exact limits lim SA_2(H_11(N))/N = 910/1021 and lim SA_2(H_14(N))/N = 2041/2224, cross-verified by 6 Lean kernels and 7-language native verifiers. Build Standard v1.2.0 73/73 (100.0%) and 100% green GitHub Actions CI across all workflows and jobs.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib in proved tier: 551 proved-tier files across 563 total Lean files, 12,328 proved theorems, 0 sorry, 0 custom axioms, 0 admit, 0 native_decide; 358 lean_lib targets, 197 defaultTargets / 238 topological modules built & 102 leanchecker-verified on GitHub Actions CI + 6-kernel Palomar packages + live negative tamper controls)
- **Library Entry Point:** `lean/Lasserre3CapSetBarrier.lean`
- **Primary Axiom Audit Script:** `lean/VerifyV023Axioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/VerifyFiniteAxioms.lean, lean/VerifyV023CriticalDualityAxioms.lean, lean/VerifyHierarchyBoundariesAxioms.lean, lean/VerifyV023UnifiedAxioms.lean, lean/VerifyAxioms.lean, neon4-dossier/lean/VerifyAxioms.lean`

## Verification Boundary (Honest Epistemic Scope)

Erdős Problem #142 ($10,000 prize) remains strictly OPEN; no asymptotic formula or order of magnitude for r_k(N) is claimed. All 551 proved-tier Lean 4.35.0 files have 0 sorries, 0 admits, 0 native_decide, and 0 custom axioms (8 fenced open-draft files are strictly isolated by scripts/lean_sorry_fence_audit.py). High-memory optional lean_lib targets (TiltedReducibleTower 18.4 GiB, AvoiderEnforcerK4N16X0..7 12.35 GiB x 8, MultiSpeciesReducibleTower, GrokMaxCardEnumTable) remain registered lean_lib targets audited locally across 6 kernels while 197 defaultTargets (238 topological modules) build and leanchecker-pass on 16 GiB GitHub Actions runners. Exploratory Moonlab/QGTL/QRNG hardware-entropy experiments are strictly quarantined in lab/ and methodology Paper 6 with honest null RCTs and zero mentions in pure-math papers. Working preprints are not peer reviewed and carry no minted DOIs.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-atlas && python3 -B scripts/lean_sorry_fence_audit.py && python3 -B scripts/verify_academic_pack.py . --require-zip --strict-current && python3 -B papers/suite/tools/verify_appendices.py --pdf && python3 -B scripts/make_manifest.py --check && (cd lean && lake build VerifyV023Axioms && lake env lean -DwarningAsError=true VerifyV023Axioms.lean && lake env leanchecker Lasserre3CapSetBarrier && lake env leanchecker SA2UniversalAndK11Exact)
```
