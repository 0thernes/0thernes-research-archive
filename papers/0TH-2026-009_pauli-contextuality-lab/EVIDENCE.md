# Evidence & Falsification Dossier — `0TH-2026-009`

**Title:** Pauli Contextuality Lab: Unified Lean 4.35.0 Formalization of Spectral Bounds, Disjoint Mermin Configurations, and Sequential Contextuality Evidence  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Quantum Contextuality  
**Version / Date:** `v3.6.0` (2026-12-06)  
**Status:** Consolidated research preprint suite (not peer reviewed; AI-assisted under human direction; 6-kernel Lean 4.35.0 & cross-platform CI verified)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-lab |
| Pinned Git Submodule | `repos/pauli-contextuality-lab` @ `7a31f156745f257f784f0ef4ac6787ebfed6c43b` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-lab/releases/tag/v3.6.0 |
| Frozen Archived PDF | `papers/0TH-2026-009_pauli-contextuality-lab/unified-contextuality.pdf` |
| Frozen PDF SHA-256 | `139dc7a7d4b5b1b7486dee51f82b4009f7e33549f4d1fecc1b2fd8d4a0191227` |
| arXiv / Source Bundle SHA-256 | `N/A (canonical TeX sources in repo papers/spectral-bounds/unified-contextuality.tex & papers/disjoint-mermin/contextuality-tensor.tex)` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-lab/actions/runs/47711545620 |
| Software Heritage SWHID | `swh:1:snp:3fe35fc5ec992fb8794d4933aa920e2e38bc9e0a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24618608 |

## Core Result

Consolidates the four archived Pauli/Mermin contextuality repositories into one unified Apache-2.0 / CC-BY-4.0 monorepo meeting Build Standard v1.2.0 (100.0%, 68/68 checks, Core 30/30) and Playbook v1.3. Ships a pinned Lean 4.35.0 + Mathlib v4.35.0 workspace (70 .lean files; all 9 standalone Track 1 finite-certificate modules live-audited in parallel CI via VerifyStandalone.lean and VerifyPhaseSeven.lean), searchable 34-node / 276-declaration Lean Blueprint with MathJax SRI, interactive Saniga geometric browser models (exact Plate 1 15-fold Singer-cycle PPIG Q+(7,2), Plate 2 7-fold Conwell heptad W(5,2) with 4Q toggle, Plate 3 9-PPIG Octagon Plate, C3 Lab PPIG, and bipartite U(210)+D(45) 9-ovoid-quadric explorer), 4 zero-overflow Tectonic PDFs (0.00pt max overfull), and 3-OS + 15-engine C11 ASan/UBSan CI (run 47711545617). Track 1 formalizes Jonah's universal and Kramers spectral floors, two-sided asymptotic 1/2 limits, five-way saturation equivalences, finite flat degrees 75, 480, 2016 and 729344, infinite non-closed pure-CCZ family |Psi_{3m}> (m>=1, contextual m>=2), lower bounds d(W(7,2))>=1455 and d(Q+(9,2))>=6444, exact four-qubit C3 binary completion optima (368 vs 344), formal geometric vertex-case membership IsCaseC1-IsCaseC15 + strict-law failure for one representative per case for all N>=4, 14 non-vacuity witnesses + 13 kernel-proved perturbed-bound refutations, and Theorems 23-27 answering M. Saniga's Nov-Dec 2026 correspondence: TrialityResiduals.lean (Q+(7,2) 315-line deletions 0, spread 210, Q(6,2) 252, ovoid 252), PGRigidity.lean (all-N PG(N-1,2) rigidity), DesarguesQuasiQuadric.lean (all-N fiber-flip 71/63 law, Desargues (10_3), ovoid parabola 1575 - 256k + 32k^2, sharp brackets on K_95, K_103, S_B^(4), S_B^+), OctadOvoidQuadrics.lean (nine-ovoid-quadric union 1,123 <= d <= 1,358, which remains open), and OctadExact308.lean (Theorem 27, Target 33: pure-algebraic 3-stage double-counting + O^+(8,2) transvection proof closing M. Saniga's octad-of-troilies bracket [303, 308] to the exact universal integer d(Q+(7,2)\{p}) = 308 for all 135 points p in Q+(7,2) and every off-quadric octad). Track 2 formalizes 100% of Eqs. 1-16 (answering Muller & Saniga arXiv:2609.19862v1 Sec. 6 with corrected 6.32%/5.99% readout-noise thresholds). Track 3 proves finite adaptive-tree sequential evidence bounds and a sharp Peres-Mermin setting-bias attack. Lean CI run 47711545620 verifies 280 explicit + 3,053 exhaustive axioms, live tamper gate, 20-module Batteries linter (0 errors), 33 targets across 6 independent kernels + SLSA attestations, Release v3.6.0 run 47765551819, and SWH snapshot swh:1:snp:3fe35fc5ec992fb8794d4933aa920e2e38bc9e0a.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 / Mathlib v4.35.0 (280 explicit #print axioms + 3,053-theorem-constant Lean.collectAxioms audit over the 50 modules imported by VerifyAll.lean; dedicated parallel CI jobs lean-verify-standalone [VerifyStandalone.lean, 8 standalone Track 1 modules incl. C3Certificate/C3Spectra, 16 explicit] and lean-verify-phase7 [VerifyPhaseSeven.lean, 7-qubit SaturatedPhaseSeven degree 729,344, 5 explicit]; live CI tamper-injection negative gate; 0 Batteries linter errors across 20 modules incl. OctadExact308; 33 cross-track targets verified across 6 independent kernels via lake comparator --paranoid in Ubuntu CI run 47711545620; Release v3.6.0)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAll.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/HoggarBound/NonVacuity.lean, lean/VerifyStandalone.lean, lean/VerifyPhaseSeven.lean`

## Preserved Component Manuscripts (Historical Provenance)

- **Spectral bounds and their limits in Pauli contextuality: exact configurations, a proof of Jonah's Conjecture E, and exact octad-of-troilies degree 308 (Track 1, v3.6.0)** (`v3.6.0 (consolidated from hoggar-bound-lab v1.9.0)`, `papers/spectral-bounds/unified-contextuality.pdf`): Primary archived PDF for 0TH-2026-009; recompiled with Tectonic (literal 0.00pt max overfull hbox) including Theorem 27 (exact universal octad-of-troilies degree d = 308 closing M. Saniga's [303, 308] bracket, OctadExact308.lean), honest open status on the nine-ovoid-quadric union [1,123, 1,358], Section 7.2 (M. Saniga et al. private communication + Figure 2b, Theorems 23-27), Acknowledgments, Tsotchke references, and CRediT/COI/ERRATA disclosures under CC-BY-4.0.
- **Cospectral Pauli carriers with different completion spectra: an exact four-qubit C3 certificate (Track 1 companion, v3.5.0)** (`v3.5.0 (consolidated from hoggar-bound-lab v0.2.0-c3-certificate)`, `papers/spectral-bounds/c3-spectral-counterexample.pdf`): Track 1 companion C3 certificate PDF archived in papers/0TH-2026-009_pauli-contextuality-lab/c3-spectral-counterexample.pdf (0.00pt max overfull).
- **Exact contextuality degrees for disjoint Mermin configurations (Track 2, v3.5.0)** (`v3.5.0 (consolidated from contextuality-tensor-lab v0.1.0)`, `papers/disjoint-mermin/contextuality-tensor.pdf`): Directly answers Section 6 of Muller & Saniga (arXiv:2609.19862v1) with private-communication credit to M. Saniga & A. Muller; recompiled with Tectonic (literal 0.00pt max overfull hbox) and archived in papers/0TH-2026-009_pauli-contextuality-lab/contextuality-tensor.pdf.
- **Contextuality Evidence Lab: Exact Sequential Certificates and a Constructive Setting-Bias Attack (Track 3, v3.5.0)** (`v3.5.0 (consolidated from contextuality-evidence-lab v1.0.0)`, `papers/sequential-evidence/whitepaper.pdf`): Freshly typeset XeLaTeX/Tectonic PDF (0.00pt max overfull) with unified VerifyAll.lean audit text and CRediT/COI/ERRATA disclosures; archived in papers/0TH-2026-009_pauli-contextuality-lab/whitepaper.pdf.

## Verification Boundary (Honest Epistemic Scope)

All 70 .lean files in the workspace are live-compiled and axiom-audited strictly within [propext, Classical.choice, Quot.sound] across three parallel Ubuntu CI jobs in run 47711545620: VerifyAll.lean (280 explicit #print axioms + 3,053 kernel theorem constants across 50 modules, live CI tamper-injection negative gate, 0 Batteries linter errors across 20 modules incl. OctadExact308, 33 cross-track Challenge/Solution targets accepted by all 6 independent kernels via lake comparator --paranoid), VerifyStandalone.lean (8 standalone Track 1 modules including C3Certificate/C3Spectra and 4-/5-qubit saturated degrees, 16 explicit), and VerifyPhaseSeven.lean (7-qubit SaturatedPhaseSeven degree 729,344, 5 explicit). 58 pytest suites (+13 subtests incl. 7/7 AST mutants killed), 3 Node tests, 11 exact verifiers, and 15 zero-warning C11 ASan/UBSan engines pass across Linux/macOS/Windows CI (run 47711545617). Remaining outside Lean: whole-case single-orbit transitivity via Jonah's Theorem B4, finite C censuses (540.3M N=9 forms, 42-orbit W(5,2) census), concrete C11/Python N=8 witness recounts (161,360,335 on W(15,2) and 38,088,999 on Q+(15,2)), closing residual integer gaps inside Theorem 25 brackets on K_95, K_103, S_B^(4), S_B^+ and the genuinely open nine-ovoid-quadric bracket [1,123, 1,358], Moonlab/QGTL/QRNG simulations, and exploratory floating-point scripts. No external peer review, hardware experiment, or external DOI beyond Zenodo is claimed; DigiCert RFC 3161 TSA + 3-calendar OpenTimestamps verified in CI; SWH swh:1:snp:3fe35fc5ec992fb8794d4933aa920e2e38bc9e0a (v3.6.0, Save Code Now #2736711).

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-lab && python scripts/verify_all.py && python scripts/stamp_timestamps.py --verify && python -m pytest -v tests/ && cd lean && lake exe cache get && lake build HoggarBound ContextualityTensor Evidence Solution VerifyAll && lake env lean VerifyAll.lean && lake comparator --config comparator.json --paranoid
```
