# Evidence & Falsification Dossier — `0TH-2026-059`

**Title:** Nonzero Marked-State Memory, Localized Linear-Density Chi-Support, and Quadratic Concave Envelope Certification for the Behrend Constant (C_4c < 2.505332199)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.1` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-behrend-4c-record-v3 |
| Pinned Git Submodule | `repos/erdos-142-behrend-4c-record-v3` @ `eccc7982d36b3aa983d516314a73572f1943ba01` |
| GitHub Release | https://github.com/0thernes/erdos-142-behrend-4c-record-v3/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-059_erdos-142-behrend-4c-record-v3/main.pdf` |
| Frozen PDF SHA-256 | `493cfbd9480cae7edb7220781f690b928191314d83fc9adc9c90400455a82694` |
| arXiv / Source Bundle SHA-256 | `3e64b1a8597d2fa076be91f1fec012d005a5914271b0e75ac2e6d6a902485037` |
| CI Verification Run | https://github.com/0thernes/erdos-142-behrend-4c-record-v3/actions/runs/49764013837 |
| Software Heritage SWHID | `swh:1:snp:5adda103c2e5325b9fd590cc111a0678486edd16` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Breaks below the 2.505332200 barrier for Entry 4c (Behrend constant for 3-AP-free sets, teorth/optimizationproblems PR #946), certifying lambda = 580,518,449/1,000,000,000 = 0.580518449 (Lambda - lambda = 8e-10, floor(10^12*G_hat(T)) = 580,518,449,349, recovering >99.5% of the true 2D continuum ceiling ~0.5805184508), C_4c <= sqrt(8*log2(10^9/580518449)) < 2.505332198192 < 2.505332199 < 2.505332200 (9th-decimal sharpness not(C_4c < 2.505332198) kernel-proved), and C_nat < 2.085825874087 < 2.085825875 via nonzero marked-state memory h_m(t) = 2*c0*(1-t/T) (c0 = -9/20,000), localized signed linear-density chi-support with exact x_*-jump elimination, quadratic concave slope envelope 1.0855 - 0.4335s - 1.9735s^2, and jointly re-optimized n = 73,728 grid.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Constructive Lean 4.35.0 (17/17 build jobs, 0 warnings, 0 sorry in Solution/PalomarSolution, 0 native_decide, 26/26 audited decls strictly [propext, Quot.sound] with 15/26 zero axioms [], zero Classical.choice, leanchecker --fresh EXIT 0, isolated zero-import PalomarChallenge compile EXIT 0, official Palomar Preflight run #49764031201 PASS, live sorry tamper rejection)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Discrete generalized carry-exclusion, nonzero marked-memory safety, quadratic concave integration, signed chi-midpoint and x_*-jump elimination, all 34 geometry/chord/concavity inequalities, exact 10-term atanh log conversion, non-vacuity, and 9th-decimal sharpness refutation are strictly constructively machine-checked in zero-Mathlib Lean 4.35.0 (26/26 declarations in [propext, Quot.sound], zero Classical.choice, leanchecker --fresh EXIT 0, official Palomar Preflight #49764031201 PASS). The 67,915-node rational witness (witness_sha256 = 273f0c2e220721a35fcfe86e580237ee57ccaa78a8995b7ab9031c005ad12fdc) and all 19 degree-5 Boole mark knots are independently verified by two zero-shared-code zero-float pure-stdlib Python Fraction verifiers (16/16 adversarial negative controls rejected; Ubuntu CI #49764013837 PASS). Continuous Fubini/Green-Wolf measure-theoretic reduction is prose-checked as in [Gu2026], [Kaw2026b], and [Don2026-4c2]. Unrefereed preprint; asterisk retained pending independent third-party replay; Erdos Problem #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
python3 -I -B verify.py --dump-witness witness_n73728.json --controls && python3 -I -B verify_independent.py --witness witness_n73728.json --expected-sha256 273f0c2e220721a35fcfe86e580237ee57ccaa78a8995b7ab9031c005ad12fdc --controls && cd lean && lake build && lake env leanchecker --fresh Solution && lake env leanchecker --fresh PalomarSolution && lake env lean VerifyAxioms.lean
```
