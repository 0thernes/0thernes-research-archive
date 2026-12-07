# Evidence & Falsification Dossier — `0TH-2026-041`

**Title:** Right2Solve: Entity-Blind Multi-Kernel Formal Verification and Passive Forensic Audit of Automated Proof Mills  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Formal Verification / Metamathematics / Scientific Benchmarking / Web Security & SRE Forensics  
**Version / Date:** `v1.3.0` (2026-12-07)  
**Status:** Independent scientific & forensic audit (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/right2solve |
| Pinned Git Submodule | `repos/right2solve` @ `de8bc9a5814cf9e616096cbae77e2803ab4bc7ad` |
| GitHub Release | https://github.com/0thernes/right2solve/releases/tag/v1.3.0 |
| Frozen Archived PDF | `papers/0TH-2026-041_right2solve/Donahue_2026_right2solve_forensic_audit.pdf` |
| Frozen PDF SHA-256 | `6d81e996973c7681e4ba29cea0bf86e39aa90e0d0d7574a8819d35e6847c732a` |
| arXiv / Source Bundle SHA-256 | `a258b1b6a117581e707a7f3c5355832dca0c28474c4f06c0598bf1f32af80c29` |
| CI Verification Run | https://github.com/0thernes/right2solve/actions/runs/47829927539 |
| Software Heritage SWHID | `swh:1:snp:d41a2eed8a0511b16fc8ddd949030cfd3e53548a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Constructs an entity-blind exact integer/rational composite benchmark (ORMEC_1000) audited identically across Lean 4.35.0, Python fractions.Fraction, and pure-integer TypeScript, proving >3x standard-weight dominance and strict dominance over all 154,751 integer simplex weight vectors with wC <= 50 (min margin 500) alongside constructive honest-loss reversals at wC = 51..100% (jleguina 71.900 > 3.700), exact conservation of the Dec 5-7 lefttosolve.com ledgers (up to 49,570 rows / 1,391,374 pts; 89.94% non-confirmed-open; 7/25 Top-25 zero-open = 291,358 pts), a 52-finding single-class Rule R7 dual audit, the Wave-6 106-theorem 6-kernel zero-Choice autoImplicit ghost-filter & Erdos #689 CRT Primorial-Waste suite (unconditionally certifying not TwoCoverable(n) for all 1 <= n <= 232 in 6-kernel Lean and <= 271 across 6 polyglot/ASM oracles, FNV-1a64 4c49cf42db05fd20, 6/6 mutants killed), 43 live @0thernes non-PR GitHub Review/Infra Issues filed on lefttosolve2/open-math-agents (0 PRs) backed by 16 frozen companion monographs, and a Grade A+ Next.js 16 reference counter-architecture with interactive /errata and /api/errata routes.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, zero Classical.choice, 48 audited declarations strictly within [] or [propext, Quot.sound], 0 sorry, 0 native_decide; accepted by 6/6 independent kernels + errexit-enforced live negative tamper gates)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 48 Lean 4.35.0 declarations are zero-Mathlib and zero-Classical.choice ([propext, Quot.sound]) and match exact Python Fraction and pure-integer TypeScript oracles across 15 entities and 154,751 simplex vectors. Web forensics are strictly passive public GET/HEAD captures (no active probing); 25/3/4 head-to-head benchmarks explicitly report 4 honest losses where lefttosolve.com leads (raw 9-day PR volume, 5,705 contributors, 11 confirmed Erdos variants, 38 vs 30 MO/MSE). Claims 0/2,000 external grand problems retired. Not peer reviewed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/right2solve && python3 scripts/build_datasets.py --verify-only && python3 scripts/verify_scoring_oracle.py && (cd lean && lake build --wfail && lake env leanchecker --fresh Right2SolveScoring && lake env lean VerifyAxioms.lean) && python3 scripts/check_readme_axioms.py
```
