# Evidence & Falsification Dossier — `0TH-2026-128`

**Title:** A folded seam for progression-free sets of integers: exact certificate and scoped Lean checks  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.1` (2026-12-31)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-folded-seam-25049 |
| Pinned Git Submodule | `repos/erdos142-folded-seam-25049` @ `2027fdad976c122a6b9c0d832f27c240c2dcd72f` |
| GitHub Release | https://github.com/0thernes/erdos142-folded-seam-25049/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-128_erdos142-folded-seam-25049/Folded-Seam.pdf` |
| Frozen PDF SHA-256 | `41796c875a98bec2a34aed5cd3f5cf5989499f98c87fa896e7a3c454a745e881` |
| arXiv / Source Bundle SHA-256 | `28cadcdd68ed39fc13409fbd24024401320893bdbe5283652bcee421b368ceb5` |
| CI Verification Run | Local verification (see repository) |
| Software Heritage SWHID | `Pending manual Save Code Now` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25839668 |

## Core Result

Unrefereed, computer-assisted folded-seam construction at exact rational rate 3629/6250 giving C_4c <= 2.5049, with limiting coefficient 2.50484990840 < sqrt(8 log_2(6250/3629)) < 2.50484990842. Exact dual-path Python Fraction verification (3,525 ordinary cells + 26 folded pieces, zero rational difference, 6/6 negative controls rejected) and scoped conditional Lean 4.35.0 kernel checks (121 audited targets).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 22 Lean files, 121 audited targets [116 main + 5 binary], leanchecker + nanoda_bin PASS, 2/2 negative controls rejected; partial and conditional on FoldEnvelope.Family J)
- **Library Entry Point:** `lean/Envelope.lean`
- **Primary Axiom Audit Script:** `checks/axioms.txt`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Exact rational arithmetic verified by dual Python Fraction paths reading the shared table.json; Lean 4.35.0 checks cover 121 named declarations and are conditional on FoldEnvelope.Family J (not discharged in Lean). Fixed-chart geometry, discrepancy, and transfer are argued in the preprint. Upper bound on C_4c only; Erdos #142 remains open; unrefereed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-folded-seam-25049 && sha256sum -c SHA256SUMS && bash replay-exact.sh
```
