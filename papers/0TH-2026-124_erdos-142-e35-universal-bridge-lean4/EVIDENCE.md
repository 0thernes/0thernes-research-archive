# Evidence & Falsification Dossier — `0TH-2026-124`

**Title:** Unconditional All-n >= 4 Unification of Degree-6 Sum-of-Squares Cap-Set Relaxations via AGL(n, F_3) Reynolds Averaging in Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Semidefinite Programming / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-e35-universal-bridge-lean4 |
| Pinned Git Submodule | `repos/erdos-142-e35-universal-bridge-lean4` @ `a63e6f03eb29fd30ea8a127bf0e7f618cd6da77c` |
| GitHub Release | https://github.com/0thernes/erdos-142-e35-universal-bridge-lean4/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-124_erdos-142-e35-universal-bridge-lean4/Donahue_2026_erdos_142_e35_universal_bridge_lean4.pdf` |
| Frozen PDF SHA-256 | `f83a8680efbb38f48d92de4275070dd66f3e79ace61d3302e6fa6d9471a3f0ff` |
| arXiv / Source Bundle SHA-256 | `fc5d5c89f50406b8eff7c4ed52ddb8f5dffaf50547faa7361c774321b0537719` |
| CI Verification Run | https://github.com/0thernes/erdos-142-e35-universal-bridge-lean4/actions/runs/51989989343 |
| Software Heritage SWHID | `swh:1:snp:f0d86f3fd6c4a587940f339da92ec318b51222b4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Resolves Erratum E35 unconditionally for every dimension n >= 4 by formalizing the exact AGL(n, F_3) Reynolds-averaging map sending any FeasibleL3PlusF3 n D mu pseudo-expectation to a ShearFourierFeasible n (DBar n D) (orbitMoments n mu) 17-orbit moment vector, transferring PSD across all three Shear-Fourier blocks (3x3 BlockS3, 12x12 realified Z[omega] BlockM6 with multiplier 18*q^2, and 4x4 realified Z[omega] BlockM2 with multiplier 54*q^2 via GL(n-2, F_3) recursive tree evaluation). Unites Link 1 and Link 2 on the single predicate FeasibleL3PlusF3 into the all-n >= 4 Degree-6 sandwich 1/6 <= L_3^+(H_3(F_3^n))/3^n <= 47/200 + 99/(200*3^(n-2)) <= 29/100 < 1/3 (strict separation margin >= 13/300 below Order-2 barrier 3^(n-1)).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 + Mathlib v4.35.0 (autoImplicit=false, relaxedAutoImplicit=false, zero sorry, zero admit, zero native_decide, 15/15 audited theorems strictly within [propext, Classical.choice, Quot.sound])
- **Library Entry Point:** `E35UniversalBridge.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in Lean 4.35.0 + Mathlib v4.35.0 (15/15 audited theorems strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero native_decide across 29 Lean files), AdversarialTests.lean (non-vacuity at n=5 and strict rejection of density 1/3 for all n>=4 and 26/100 at n=5), independent exact-rational Python oracle (verify_e35_oracle.py ALL_PASSED), and permanent Software Heritage snapshot swh:1:snp:f0d86f3fd6c4a587940f339da92ec318b51222b4 (doi: null). Scope boundaries: Erdos Problem #142 remains OPEN worldwide (0/2,000 grand Mega-Atlas problems retired); characterizes the Degree-6 Lasserre relaxation L_3^+(H_3(F_3^n)) and does not improve r_3(F_3^n) beyond Ellenberg-Gijswijt. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-e35-universal-bridge-lean4 && sha256sum -c CHECKSUMS.sha256 && lake exe cache get && lake build E35UniversalBridge VerifyAxioms AdversarialTests && python3 verify_e35_oracle.py
```
