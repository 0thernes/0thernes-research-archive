# Evidence & Falsification Dossier — `0TH-2026-009`

**Title:** Pauli Contextuality Lab: Unified Lean 4.35.0 Formalization of Spectral Bounds, Disjoint Mermin Configurations, and Sequential Contextuality Evidence  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Foundations / Quantum Contextuality  
**Version / Date:** `v3.5.1` (2026-12-04)  
**Status:** Consolidated research preprint suite (not peer reviewed; AI-assisted under human direction; 6-kernel Lean 4.35.0 & cross-platform CI verified)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-lab |
| Pinned Git Submodule | `repos/pauli-contextuality-lab` @ `0dd4adafc3dd6fb880bdf80824ec42dfcf6a2eb6` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-lab/releases/tag/v3.5.1 |
| Frozen Archived PDF | `papers/0TH-2026-009_pauli-contextuality-lab/unified-contextuality.pdf` |
| Frozen PDF SHA-256 | `ae30193f5471947bd5b905acdc9582f6b9d270649ffefc91b910ed53a04c5a0e` |
| arXiv / Source Bundle SHA-256 | `N/A (canonical TeX sources in repo papers/spectral-bounds/unified-contextuality.tex & papers/disjoint-mermin/contextuality-tensor.tex)` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-lab/actions/runs/47463980146 |
| Software Heritage SWHID | `swh:1:snp:a1780795e1098958ca7c7a216e877e89fe9bfd79` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24618608 |

## Core Result

Consolidates the four archived Pauli/Mermin contextuality repositories into one unified Apache-2.0 / CC-BY-4.0 monorepo meeting Build Standard v1.2.0 (100.0%, 68/68 checks, Core 30/30) and Playbook v1.3. Ships a pinned Lean 4.35.0 + Mathlib v4.35.0 workspace (69 .lean files; all 9 standalone Track 1 finite-certificate modules live-audited in parallel CI via VerifyStandalone.lean and VerifyPhaseSeven.lean), searchable 33-node / 269-declaration Lean Blueprint with MathJax SRI, interactive Saniga geometric browser models (7-fold Conwell heptad W(5,2), exact Plate 1 15-fold Singer-cycle PPIG Q+(7,2) [30 outer-rim + 75 exact chord-aligned nodes], Plate 2 7-fold Conwell heptad W(5,2) [central III/IIII hex, 5 colored triangles/dots, 4Q Plate-2 toggle], Plate 3 9-PPIG Octagon Plate, C3 Lab PPIG, and bipartite U(210)+D(45) 9-ovoid-quadric explorer), explicit Sp(2N,2) witness isomorphism verifier & hyperbolic quasi-quadric (135/1,095/75) Qontextium exports, 4 zero-overflow Tectonic PDFs (0.00pt max overfull), and 3-OS + 15-engine C11 ASan/UBSan CI (run 47438633008). Track 1 formalizes Jonah's universal and Kramers spectral floors, two-sided asymptotic 1/2 limits, five-way saturation equivalences, finite flat degrees 75, 480, 2016 and 729344, infinite non-closed pure-CCZ family |Psi_{3m}> (m>=1, contextual m>=2), lower bounds d(W(7,2))>=1455 and d(Q+(9,2))>=6444, exact four-qubit C3 binary completion optima (368 vs 344), formal geometric vertex-case membership IsCaseC1-IsCaseC15 + strict-law failure for one representative per case for all N>=4, 14 non-vacuity witnesses + 13 kernel-proved perturbed-bound refutations, and Theorems 23-26 answering M. Saniga's Nov-Dec 2026 correspondence (TrialityResiduals.lean: exact Q+(7,2) 315-line deletion degrees 0, universal spread 210, universal Q(6,2) 252, triality-dual ovoid 252 beating floor 204 by +48; PGRigidity.lean: pure-algebra all-N PG(N-1,2) rigidity forcing >= 166,115,415 on W(15,2) vs C11 verified witness 161,360,335 and Q+(15,2) witness 38,088,999; DesarguesQuasiQuadric.lean: universal all-N [DHOP] fiber-flip 71/63 law, Desargues (10_3), ovoid context parabola 1575 - 256k + 32k^2, decoupling/non-saturation of S_B^+, and sharp Mermin-Peres brackets on K_95, K_103, S_B^(4), S_B^+; OctadOvoidQuadrics.lean: universal Theorem 26 proving every off-quadric octad of eight quadratic W(5,2) troilies equals Q+(7,2)\{p_*} with 134 observables, 1,540 contexts, and 303 <= d <= 308, and the union L_{9Q}(O) of nine ovoid-indexed Q+(7,2)'s has 255 observables, 4,725 contexts, automatic inclusion of the tenth base quadric, bipartite U(210)+D(45) split with Cl_9 norm bound ||A_D||_op <= 15, and universal bipartite SOS bounds 1,123 <= d <= 1,358) plus M. Saniga et al.'s private-communication section & Figure 2b. Track 2 formalizes 100% of Eqs. 1-16 (GeneralTheory.lean, ActualModel.lean, SeedSupport.lean), answering Muller & Saniga (arXiv:2609.19862v1 Sec. 6) with corrected 6.32%/5.99% readout-noise thresholds. Track 3 proves finite adaptive-tree sequential evidence bounds and a sharp Peres-Mermin setting-bias attack. Lean CI run 47438633157 verifies 273 explicit + 3,019 exhaustive axioms, live tamper-injection negative gate, 19-module Batteries linter (0 errors), 32 targets across 6 independent kernels + SLSA attestations, alongside Release v3.5.0 run 47445706812 and SWH snapshot swh:1:snp:a1780795e1098958ca7c7a216e877e89fe9bfd79.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 / Mathlib v4.35.0 (273 explicit #print axioms + 3,019-theorem-constant Lean.collectAxioms audit over the 49 modules imported by VerifyAll.lean [1,527 non-Challenge authored declarations across 69 files]; dedicated parallel CI jobs lean-verify-standalone [VerifyStandalone.lean, 8 standalone Track 1 modules incl. C3Certificate/C3Spectra, 16 explicit] and lean-verify-phase7 [VerifyPhaseSeven.lean, 7-qubit SaturatedPhaseSeven degree 729,344, 5 explicit]; live CI tamper-injection negative gate; 0 Batteries linter errors across 19 modules; 32 cross-track targets verified across 6 independent kernels via lake comparator --paranoid in Ubuntu CI run 47463980146; Release v3.5.1)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAll.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/HoggarBound/NonVacuity.lean, lean/VerifyStandalone.lean, lean/VerifyPhaseSeven.lean`

## Preserved Component Manuscripts (Historical Provenance)

- **Spectral bounds and their limits in Pauli contextuality: exact configurations and a proof of Jonah's Conjecture E (Track 1, v3.5.0)** (`v3.5.0 (consolidated from hoggar-bound-lab v1.9.0)`, `papers/spectral-bounds/unified-contextuality.pdf`): Primary archived PDF for 0TH-2026-009; recompiled with Tectonic (literal 0.00pt max overfull hbox) including Section 7.2 (M. Saniga et al. private communication + Figure 2b, Theorems 23-26 incl. Section 7.2.5 Octad of 8 Troilies & 9 Ovoid Quadrics), Acknowledgments, Tsotchke references, and CRediT/COI/ERRATA disclosures under CC-BY-4.0.
- **Cospectral Pauli carriers with different completion spectra: an exact four-qubit C3 certificate (Track 1 companion, v3.5.0)** (`v3.5.0 (consolidated from hoggar-bound-lab v0.2.0-c3-certificate)`, `papers/spectral-bounds/c3-spectral-counterexample.pdf`): Track 1 companion C3 certificate PDF archived in papers/0TH-2026-009_pauli-contextuality-lab/c3-spectral-counterexample.pdf (0.00pt max overfull).
- **Exact contextuality degrees for disjoint Mermin configurations (Track 2, v3.5.0)** (`v3.5.0 (consolidated from contextuality-tensor-lab v0.1.0)`, `papers/disjoint-mermin/contextuality-tensor.pdf`): Directly answers Section 6 of Muller & Saniga (arXiv:2609.19862v1) with private-communication credit to M. Saniga & A. Muller; recompiled with Tectonic (literal 0.00pt max overfull hbox) and archived in papers/0TH-2026-009_pauli-contextuality-lab/contextuality-tensor.pdf.
- **Contextuality Evidence Lab: Exact Sequential Certificates and a Constructive Setting-Bias Attack (Track 3, v3.5.0)** (`v3.5.0 (consolidated from contextuality-evidence-lab v1.0.0)`, `papers/sequential-evidence/whitepaper.pdf`): Freshly typeset XeLaTeX/Tectonic PDF (0.00pt max overfull) with unified VerifyAll.lean audit text and CRediT/COI/ERRATA disclosures; archived in papers/0TH-2026-009_pauli-contextuality-lab/whitepaper.pdf.

## Verification Boundary (Honest Epistemic Scope)

All 69 .lean files in the workspace are live-compiled and axiom-audited strictly within [propext, Classical.choice, Quot.sound] across three parallel Ubuntu CI jobs in run 47438633157: VerifyAll.lean (273 explicit #print axioms + 3,019 kernel theorem constants across 49 modules / 1,527 non-Challenge authored declarations, live CI tamper-injection negative gate, 0 Batteries linter errors across 19 modules, 32 cross-track Challenge/Solution targets accepted by all 6 independent kernels via lake comparator --paranoid), VerifyStandalone.lean (8 standalone Track 1 modules including C3Certificate/C3Spectra and 4-/5-qubit saturated degrees, 16 explicit), and VerifyPhaseSeven.lean (7-qubit SaturatedPhaseSeven degree 729,344, 5 explicit). 58 pytest suites (+13 subtests incl. 7/7 AST source-code mutants killed), 3 Node tests, 11 exact verifiers, and 15 zero-warning C11 ASan/UBSan engines pass across Linux/macOS/Windows CI (run 47438633008). Remaining outside Lean: whole-case single-orbit transitivity via Jonah's Theorem B4, finite C censuses (540.3M N=9 forms, 42-orbit W(5,2) census), concrete C11/Python N=8 witness recounts (161,360,335 on W(15,2) and 38,088,999 on Q+(15,2)), closing residual integer gaps inside Theorem 25 brackets on K_95, K_103, S_B^(4), S_B^+ and Theorem 26 brackets ([303,308] and [1123,1358]), Moonlab/QGTL/QRNG simulations, and exploratory floating-point scripts (100% of Track 2 Eqs. 1-16 are kernel-proved inside Lean 4.35.0). No external peer review, hardware experiment, or external DOI is claimed; DigiCert RFC 3161 TSA + 3-calendar OpenTimestamps verified in CI; SWH swh:1:snp:a1780795e1098958ca7c7a216e877e89fe9bfd79 (v3.5.0, Save Code Now #2726292).

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-lab && python scripts/verify_all.py && python scripts/stamp_timestamps.py --verify && python -m pytest -v tests/ && cd lean && lake exe cache get && lake build HoggarBound ContextualityTensor Evidence Solution VerifyAll && lake env lean VerifyAll.lean && lake comparator --config comparator.json --paranoid
```
