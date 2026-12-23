# Evidence & Falsification Dossier — `0TH-2026-075`

**Title:** The Pauli Contextuality Atlas: A 100-Item Cross-Domain Taxonomy, Escalation Towers, Bridges, and Machine-Checked Lean 4 Theorems on Multi-Qubit Polar Spaces  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Contextuality / Finite Symplectic Geometry / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-atlas |
| Pinned Git Submodule | `repos/pauli-contextuality-atlas` @ `37886c0706961c186fef6f9aa392809d3059960e` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-atlas/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-075_pauli-contextuality-atlas/main.pdf` |
| Frozen PDF SHA-256 | `82ce047e152c775de58c04a7f336960becbd890c7f89dcdcc3e546dff349fb25` |
| arXiv / Source Bundle SHA-256 | `d5e20538f4ac8b0fd9e1e9eda2f1a06bc94ed1f103b0c09f78b9e89de850c73b` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-atlas/actions/runs/51204603505 |
| Software Heritage SWHID | `swh:1:snp:f6709d86bdb3bee56f507dbd22a5d85155733c7c` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified Pauli contextuality Atlas (100 grounded findings across 10 classes x 10 items, 161 domain incidences, 32 primary references, 9 verified 0thernes quantum repos, 31-row N=2..8 ladder, 6 Escalation Towers, 8 Cross-Domain Bridges, 56x58 directed knowledge graph, zero-CDN WCAG 2.2 AA Observatory, 0-warning 6-page AMS-LaTeX monograph) paired with 9 zero-Mathlib Lean 4.35.0 theorems independently verified by Ubuntu leanchecker --fresh Solution (CI #51204603505): (1) PRB-03 resolved in strictly [propext] across all 270 Latin/Greek PG(3,2) solids and all 960+960 spreads of Q+(7,2), proving Exact Affine Conservation (#Doily,#Hyp,#Prod)=(2p,9-3p,p) in 1:3:9:27 ratio and D_4-triality preservation of the Zero-Two Gap [760,192,0,8] (contrasting Theorem 23's degree split 210 != 252); (2) PRB-01 exact U-flip conservation, exact closed-form D(45)-variable elimination (2^255 -> 2^210), and One-Bit IIIY (code 17) Flip theorem dropping cssSign4 1,365 -> 1,358 strictly in [propext]; (3) GAP-02 exact 3 Type-A ({17,35,50}) vs 7 Type-B Kramers-28 dichotomy on E'_{0,1,2} across all 2^63 masks & PRB-02 universal zero-gauge 120x120 Kramers-Hermitian block halving on five-qubit Q-(9,2) across all 2^255 masks; (4) BRG-01 general signed 3-uniform hypergraph H^1 coboundary invariance ([Quot.sound]) and fractional negative-parity-circuit packing duality.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, autoImplicit = false, zero sorry, zero native_decide, zero maxRecDepth overrides, Ubuntu lake env leanchecker --fresh Solution exit 0 + live negative tamper rejection)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 9 exported theorems in lean/Solution.lean pass Lean 4.35.0 lake build (zero Mathlib, zero sorry, zero native_decide), VerifyAxioms.lean (strictly within [propext, Classical.choice, Quot.sound], with solve_spreads_960_triality_taxonomy and solve_one_bit_iiiy_flip_1358 strictly [propext] only), Ubuntu leanchecker --fresh Solution (exit 0), live negative tamper gate, sha256sum --strict -c CHECKSUMS.sha256, and all 4 exact Python solvers in CI #51204603505. The 13 B_4^+-orbit census for PRB-03 is checked in exact Python. Exact degrees of L_9Q(O) in [1,260, 1,358] (PRB-01) and Q-(9,2) in [6,510, 7,087] (PRB-02), full 19-orbit SDP internalization (GAP-02), and post-Dec 15 Gmail check (MAIL-10) remain OPEN/pending. Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-atlas && sha256sum --strict -c CHECKSUMS.sha256 && python3 solvers/verify_atlas_integrity.py && cd lean && lake build PauliContextualityAtlas.SpreadSplitsBase && lake build PauliContextualityAtlas.SpreadSplitsLatin && lake build PauliContextualityAtlas.SpreadSplitsGreek && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution
```
