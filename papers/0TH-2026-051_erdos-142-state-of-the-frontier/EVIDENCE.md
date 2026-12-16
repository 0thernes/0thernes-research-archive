# Evidence & Falsification Dossier — `0TH-2026-051`

**Title:** State of the Frontier on Erdos Problem #142: Living Comparative Synthesis, Interactive Atlas, Verification Lab, and 30-Tier Audit (Edition 1.4.0)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Living Synthesis / Reproducible Software  
**Version / Date:** `v1.4.0` (2026-12-15)  
**Status:** Research preprint / living synthesis (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-state-of-the-frontier |
| Pinned Git Submodule | `repos/erdos-142-state-of-the-frontier` @ `7e1a5e47631d987a2a2ff3d50393644403af2cd6` |
| GitHub Release | https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/7e1a5e47631d987a2a2ff3d50393644403af2cd6 |
| Frozen Archived PDF | `papers/0TH-2026-051_erdos-142-state-of-the-frontier/Erdos142_StateOfTheFrontier_WhitePaper.pdf` |
| Frozen PDF SHA-256 | `95a67aa3bbc8a1101ba98dbae4aca0b855ee8a67b3d006ced639d23e9aa3587f` |
| arXiv / Source Bundle SHA-256 | `not-applicable-synthesis-edition` |
| CI Verification Run | https://github.com/0thernes/erdos-142-state-of-the-frontier/actions |
| Software Heritage SWHID | `swh:1:snp:10b9e95a3c485549ffdf850f967f58970156ab0e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25240534 |

## Core Result

Synthesizes and cross-audits 22 mathematical results, 31 public GitHub records, 89 ecosystem repositories, 2,126 catalogue rows, and 28 project decisions across a 69-page report, WhitePaper.pdf, interactive Atlas.html, Verification Lab.html, and 30-tier audit, with 24/24 cross-browser (Chromium 160, Firefox 162, WebKit 27.2) + axe-core WCAG 2.1 AA checks passing (0 violations).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Std-only Lean 4.35.0 pinned witness/bridge files (formal/Witness70.lean, formal/Chart5.lean, formal/Pencil54.lean; 6 axiom-audited declarations strictly within [propext, Classical.choice, Quot.sound]) paired with 1,200 seeded differential tests, 231 SHA-256 manifest checks, and a 24-run Chromium/Firefox/WebKit + axe-core WCAG 2.1 AA audit (0 errors, 0 violations)
- **Library Entry Point:** `formal/Witness70.lean`
- **Primary Axiom Audit Script:** `formal/replay.py`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Living comparative synthesis and verification harness; does not claim a new asymptotic bound on r_k(N) or a solution to Erdos Problem #142 (which remains strictly OPEN). Standard verify.py validates stored receipts and 1,200 seeded differential tests without re-solving full external SAT/Lean builds. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-state-of-the-frontier && python3 -B verify.py && python3 -B tasks.py audit
```
