# Evidence & Falsification Dossier — `0TH-2026-109`

**Title:** Periodic Lifts for Progressions of Lengths 5 Through 8: Choice-Free Lean 4.35.0 Certificates and Corrected Two-Strip Orbit Geometry  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.1.0` (2026-12-21)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-tier3-periodic-lifts-lean4 |
| Pinned Git Submodule | `repos/erdos-142-tier3-periodic-lifts-lean4` @ `41d1c9194d3a68a6b521e645dd9264f0184e90d2` |
| GitHub Release | https://github.com/0thernes/erdos-142-tier3-periodic-lifts-lean4/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-109_erdos-142-tier3-periodic-lifts-lean4/Donahue_2026_tier3_periodic_lifts_lean4.pdf` |
| Frozen PDF SHA-256 | `a0992fdc6538a0be87f27c63091b84c00ad1d6c22b53b6b1b89ff2f60f65c289` |
| arXiv / Source Bundle SHA-256 | `84851546c4069e6996abb29a55de072722f88f2420f4a82cf9d99ad52455709b` |
| CI Verification Run | https://github.com/0thernes/erdos-142-tier3-periodic-lifts-lean4/actions/runs/50714488186 |
| Software Heritage SWHID | `swh:1:snp:0b01dfdfea83481eaad88b79edc2dbecf8014b79` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Choice-free zero-Mathlib Lean 4.35.0 formalization (36 audited declarations strictly under [propext, Quot.sound]) of all finite certificates, algebraic reductions, and exact atanh logarithm enclosures underlying Tier-3 (k=5..8) periodic lifts following Lewis (2026): C_5 = C_6 < 5.017961 (sharp refutation 5.017960), C_7 < 3.8889861 (all 626 SEVEN polygons / 2,144 distinct polygon-vertex pairs, m=4 mod-4 quadratic exclusion rho_2=23/90, gamma=2/3; sharp refutation 3.8889860), and C_8 < 3.2872548 (Prop 10 quartic S(z)^2 - G(z) = R(z) and weighted witness; sharp refutation 3.2872547), plus v1.1.0 corrected two-strip square-orbit geometry (full-height strips have area 3/8 while horizontal support excludes every translate of the period-4 orbit; 2m+1 grid pairs yield area 1/16).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, zero Classical.choice, 36 audited declarations strictly within [propext, Quot.sound], fresh leanchecker on PalomarSolution and StructuralBarriers, Ubuntu CI #50714488186 SUCCESS)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Lean 4.35.0 verifies every finite polygon/grid certificate, algebraic identity, rational atanh enclosure, and structural barrier strictly under [propext, Quot.sound]. Passing from digit-block parameters to asymptotic integer sets r_k(N) relies on the unformalized continuum discretization arguments of Lewis (2026); v1.1.0 explicitly corrects the v1.0.0 two-strip area overstatement. Erdos Problem #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
python -I -B verify.py --controls && python -I -B verify_independent.py --controls && cd lean && lake build && lake env leanchecker --fresh PalomarSolution
```
