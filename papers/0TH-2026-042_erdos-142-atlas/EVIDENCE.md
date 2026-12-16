# Evidence & Falsification Dossier — `0TH-2026-042`

**Title:** Erdős #142 Atlas (Edition 12.0): Live-CI Sharded Behrend Towers, Two-Sided Degree-6 SoS Cap-Set Sandwiches, and Universal Prime-Resonance Sherali–Adams Laws  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Convex Optimization / Formal Verification  
**Version / Date:** `v0.24.0` (2026-12-07)  
**Status:** Working research atlas & preprint suite (not peer reviewed; AI-assisted under human direction; Lean 4.35.0 & 3-OS CI verified)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Pinned Git Submodule | `repos/erdos-142-atlas` @ `2011171bf2f4a09557d31538500459999933569a` |
| GitHub Release | https://github.com/0thernes/erdos-142-atlas/releases/tag/v0.24.0 |
| Frozen Archived PDF | `papers/0TH-2026-042_erdos-142-atlas/E142-P1-Main-White-Paper.pdf` |
| Frozen PDF SHA-256 | `332f145a6a505ec235c5446896ef558bafa54d9bce8215efd4259fd289413679` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-atlas/actions/runs/48007948355 |
| Software Heritage SWHID | `swh:1:snp:8d1324a9476477119461eb3e71549d8681b95e3b` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25240523 |

## Core Result

Edition 12.0 (v0.24.0) of the Erdős #142 Atlas integrates 777 findings, 290 bounds, a 5-paper white-paper suite (E142-P1..P5, 118 pp, 61/61 Git-blob appendix digests verified), a 10-format A24 academic pack (18/18 checks pass, ZIP 3.65 MiB), 22 single-topic journal preprints (Papers 1-21 incl. 2a/2b; 5 priority arXiv tarballs clean-room Tectonic verified with 0 warnings/0 overfulls), 16 standalone Palomar packages, and 614 proved-tier zero-Mathlib Lean 4.35.0 files (13,371 proved theorems, 0 sorries, 0 custom axioms, 1,316 audited root theorems across 27 Verify*Axioms files). Headline v0.24.0 advances: (1) sharded both world-record Behrend reducible towers (TiltedReducibleTower 11 shards; MultiSpeciesReducibleTower 23 shards, r_infty in [0.559472, 0.559714], C' < 2.15549 beating Elsholtz-Roth 2026) via zero-axiom checkPairs_slice_join from 18.4 GiB OOM down to < 2 GiB/shard so both compile and leanchecker-pass LIVE on 16 GiB GitHub Actions CI (with independent numerical optimization confirming 0.559472 achieves 99.9995% of the ~0.559475 multi-species affine/convex ceiling); (2) integrated DS21 Paper 21 (Lasserre3CapSetLinearBarrier 3^n/6, choice-free Lasserre3CapSetUpper compressing the Degree-6 cap-set sandwich 2.666x to [1/6, 47/200], exact F_3^3 floor separation 9 <= L_3^SF <= 91/10 < 10 < 52/5 <= L_2^+, universal infinite-window coprime-step SA_2 no-go for all k >= 5, and exact SA_2(H_17) = 3856/4129 extending unbroken exact SA_2 to 15 rungs k = 3..17); (3) verified & promoted 7 rescued zero-sorry modules (PG(n,3) L_3^+ >= 3^n/7, exact 5-tier cap-set SA tower with 4 zero-axiom phase jumps, odd-abelian monoidal L_2^{loc+} closure) plus the 6-module finite Behrend transfer chain. Build Standard v1.2.0 73/73 (100.0%) and 100% green CI (run 48007948355).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib in proved tier: 614 proved-tier files across 626 total Lean files, 13,371 proved theorems, 0 sorry, 0 custom axioms, 0 admit, 0 native_decide; 415 lean_lib targets, 263 defaultTargets including both sharded world-record Behrend reducible towers TiltedReducibleTower & MultiSpeciesReducibleTower compiled and leanchecker-verified live on 16 GiB GitHub Actions CI + 16 standalone Palomar packages + live negative tamper controls)
- **Library Entry Point:** `lean/MultiSpeciesReducibleTower.lean`
- **Primary Axiom Audit Script:** `lean/VerifyV023UnifiedAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/VerifyV022UnifiedAxioms.lean, lean/VerifyV023Axioms.lean, lean/VerifyCapSetDeg6SandwichAxioms.lean, lean/VerifyV024RescuedAxioms.lean, lean/VerifyBehrendTransferAxioms.lean, lean/VerifyFiniteAxioms.lean, lean/VerifyAxioms.lean, neon4-dossier/lean/VerifyAxioms.lean`

## Verification Boundary (Honest Epistemic Scope)

Erdős Problem #142 ($10,000 prize) remains strictly OPEN; no asymptotic formula or order of magnitude for r_k(N) is claimed. All 614 proved-tier Lean 4.35.0 files have 0 sorries, 0 admits, 0 native_decide, and 0 custom axioms (8 fenced open-draft files are strictly isolated by scripts/lean_sorry_fence_audit.py). Both sharded Behrend reducible towers (TiltedReducibleTower, MultiSpeciesReducibleTower), all DS21 Paper 21 modules, all 7 rescued modules, and all 6 Behrend transfer modules now build and leanchecker-pass LIVE inside 16 GiB GitHub Actions CI (263 defaultTargets, 415 lean_lib). Exploratory Moonlab/QGTL/QRNG hardware-entropy experiments remain strictly quarantined in lab/ and methodology Paper 6 with honest null RCTs and zero mentions in pure-math papers. Working preprints are unrefereed and carry no externally minted DOIs or arXiv IDs (docs/SUBMISSION_PACKAGE_V024.md & .zenodo.json prepare human deposit without fabricating identifiers).

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-atlas && python3 -B scripts/lean_sorry_fence_audit.py && python3 -B scripts/verify_academic_pack.py . --require-zip --strict-current && python3 -B papers/suite/tools/verify_appendices.py --pdf && python3 -B scripts/make_manifest.py --check && (cd lean && lake build TiltedReducibleTower MultiSpeciesReducibleTower VerifyCapSetDeg6SandwichAxioms VerifyV024RescuedAxioms && lake env leanchecker MultiSpeciesReducibleTower && lake env leanchecker Lasserre3CapSetLinearBarrier && lake env leanchecker CapSetSATowerExact && lake env leanchecker Lasserre2AbelianMonoidal)
```
