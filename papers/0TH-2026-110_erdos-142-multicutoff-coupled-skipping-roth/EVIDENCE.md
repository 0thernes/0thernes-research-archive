# Evidence & Falsification Dossier — `0TH-2026-110`

**Title:** Sharp Multi-Cutoff Coupled-Skipping Certificates (A_0 = 1.73504) and an All-s Farkas Dual Bottleneck Ceiling (A_0 = 1.73502)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-multicutoff-coupled-skipping-roth |
| Pinned Git Submodule | `repos/erdos-142-multicutoff-coupled-skipping-roth` @ `3d9a2aa0382daf9b40a6071db9496a00bd5bd88e` |
| GitHub Release | https://github.com/0thernes/erdos-142-multicutoff-coupled-skipping-roth/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-110_erdos-142-multicutoff-coupled-skipping-roth/Donahue_2026_multicutoff_coupled_skipping_roth.pdf` |
| Frozen PDF SHA-256 | `bc9fe78386394f1cf9202c99efa5ceed83a27256ec63ad4e5bf06269afcc6c07` |
| arXiv / Source Bundle SHA-256 | `d27b9690c4fd71d378aaf8c1b0f13feddeef89aa3cb5286e3b0f1f964c007f1a` |
| CI Verification Run | https://github.com/0thernes/erdos-142-multicutoff-coupled-skipping-roth/actions/runs/51944581247 |
| Software Heritage SWHID | `swh:1:snp:9cf779cf0393ce4cbf6803cc3bc9ed3a5f8ff5bb` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Six-kernel choice-free zero-Mathlib Lean 4.36.0 formalization (23 audited declarations strictly within [propext, Quot.sound], Ubuntu CI #51944581247 SUCCESS, SWH swh:1:snp:9cf779cf) resolving the finite-dimensional Proposition 6.13 + Section 7 coupled-skipping optimization frontier of Lewis (2026) from both sides: (1) sharp 4-experiment primal certificates at A_0 = 1.73504 (theta_3 = 1/3.73504, 16 adaptive turning-point tiles / 72 vertices, beating Lewis's 2-cutoff 1.7351) and high-margin companion A_0 = 1.73505 (11 tiles / 52 vertices, margin > 1.53e-5) with both Section 7 contact contradictions; and (2) an unconditional All-s Farkas Dual Bottleneck Ceiling proving via a 2-regime split at s* = 0.53668 (24 shifted quadratics in d = |s - s*| >= 0 all having c_2 <= 0, c_1 <= 0, c_0 < 0) that no boundary-limit m-experiment Proposition 6.13 certificate exists at A_0 = 1.73502 (or 1.73500) for any real s and any m >= 1, trapping the optimal threshold inside A* in (1.73502, 1.73504].

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, zero Classical.choice, 23 audited declarations strictly within [propext, Quot.sound], 6/6 independent kernels PASS locally: lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, Rust nanoda_bin; Ubuntu CI #51944581247 SUCCESS)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Lean 4.36.0 verifies every primal rational inequality, adaptive trapezoid lower envelope, universal simplex/Farkas reduction lemma, and all-s shifted quadratic dual certificate strictly under [propext, Quot.sound]. The underlying unrefereed analytic/Bohr/probabilistic framework of Lewis (2026) reducing r_3(N) to Proposition 6.13 + Section 7 is NOT formalized in Lean 4; end-to-end formalized Lean 4 r_3(N) supremacy remains Ciracioglu (2026) (theta_3 = 1/4 up to loglog N). Erdos Problem #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
python -I -B verify.py --controls && python -I -B verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh PalomarSolution
```
