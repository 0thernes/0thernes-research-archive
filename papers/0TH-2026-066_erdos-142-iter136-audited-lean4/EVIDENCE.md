# Evidence & Falsification Dossier — `0TH-2026-066`

**Title:** A Forensic Audit and Zero-Mathlib Lean 4.36.0 Verified Suite for the 131-Module Erdos Problem #142 Research Corpus (Iterations 1-136)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Forensic Audit  
**Version / Date:** `v1.0.0` (2026-12-21)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-iter136-audited-lean4 |
| Pinned Git Submodule | `repos/erdos-142-iter136-audited-lean4` @ `6f477499f08b581472e05918f49a92d528017006` |
| GitHub Release | https://github.com/0thernes/erdos-142-iter136-audited-lean4/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-066_erdos-142-iter136-audited-lean4/main.pdf` |
| Frozen PDF SHA-256 | `643302e81a0256a97cd27879f1f17b90d320c50dcf3a54043c53bac707e7ade9` |
| arXiv / Source Bundle SHA-256 | `044417bce039d2a9fa1d9acd1967dd852de88e1fb2abc61e687d0559f43adec6` |
| CI Verification Run | https://github.com/0thernes/erdos-142-iter136-audited-lean4/actions/runs/50909785841 |
| Software Heritage SWHID | `swh:1:rev:6f477499f08b581472e05918f49a92d528017006` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Line-by-line forensic audit and complete standalone zero-Mathlib Lean 4.36.0 reconstruction of all 131 modules from the Erdos Problem #142 Iterations 1-136 corpus (123,453 lines, 4,885 public theorems, 0 sorry, 0 native_decide, 0 warnings, independent leanchecker --fresh exit 0). Establishes why raw browser extracts compiled at 3/131 (Python string checks without invoking Lean), preserves the raw 3/131 record untouched, proves 111 sound modules verbatim, expands 3 generator templates (including a newly verified 110-point 5-AP-free witness in F_7^3 beating 107 across all 2,793 lines), couples 4 conditional vaults, and formally refutes 13 genuinely false raw statements, invalid finite witnesses, and impossible universal density-increment premises inside Lean 4.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, leanchecker --fresh verified)
- **Library Entry Point:** `Iter136Audited.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 131 standalone zero-Mathlib modules (4,885 public theorems: 479 axiom-free, 2,444 strictly in [propext, Quot.sound], 1,962 using Classical.choice, 0 forbidden axioms) pass Lean 4.36.0 lake build (266 jobs, 0 warnings), independent lake env leanchecker --fresh Iter136Audited (exit 0), 7 independent exact-integer Python oracles, and live negative tamper controls. Intrinsic revision SWHID recorded (live Software Heritage web ingestion pending manual Save Code Now). Formalizations of known theorems do not establish mathematical priority; conditional vaults do not discharge external hypotheses; raw unedited extracts remain 3/131; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-iter136-audited-lean4 && python3 -I -B scripts/verify_all.py && lake env leanchecker --fresh Iter136Audited && sha256sum -c CHECKSUMS.sha256
```
