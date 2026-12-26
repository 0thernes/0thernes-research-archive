# Evidence & Falsification Dossier — `0TH-2026-123`

**Title:** An Unconditional All-N Pure-Kernel Lean 4 Proof of the Round-3 Sherali-Adams Lower Bound SA_3(H_3(N)) >= (952/2475) N  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Linear Programming Hierarchies / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-sa3-952-alln-lean4 |
| Pinned Git Submodule | `repos/erdos-142-sa3-952-alln-lean4` @ `1ff5871c39422000694899d3fa043ae1ebe9d690` |
| GitHub Release | https://github.com/0thernes/erdos-142-sa3-952-alln-lean4/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-123_erdos-142-sa3-952-alln-lean4/Donahue_2026_erdos_142_sa3_952_alln_lean4.pdf` |
| Frozen PDF SHA-256 | `a680897a2144763fc0c1f67419785c0f7ea0ceee212940bc581a31cc8b894fa9` |
| arXiv / Source Bundle SHA-256 | `f76247f9b5abc623c556e9a93f3ac34107c0857ec0f671c7a0cf852a746f1c52` |
| CI Verification Run | https://github.com/0thernes/erdos-142-sa3-952-alln-lean4/actions/runs/51989995413 |
| Software Heritage SWHID | `swh:1:snp:998a737f192b636612029b606391dc8d96072791` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Constructs an explicit integer-scaled (D=49,500), affine-invariant, 6-ratio pseudo-distribution y952 on subsets of size <= 4 and proves unconditionally for EVERY N : Nat inside pure-kernel zero-Mathlib Lean 4.35.0 (sa3_952_symFeasible_all_N, sa3_952_beats_three_eighths_all_N) that y952 is permutation-invariant and Round-3 Sherali-Adams feasible on the 3-AP hypergraph H_3(N) with exact singleton sum 19,040*N, establishing SA_3(H_3(N))/N >= 19040/49500 = 952/2475 (~0.384646, strictly exceeding 3/8 by 191/19,800 and 1/3 by 127/2475) without finite-N LP truncation. Independent exact-integer Python oracle brute-forces all 27,624 atoms and 149,539 lifts across N=1..12 (min=0).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Lean 4.35.0 (strict pure-kernel decide / decide +kernel, zero sorry, zero admit, zero native_decide, 12/12 audited theorems strictly within [propext, Classical.choice, Quot.sound], 5 strictly choice-free)
- **Library Entry Point:** `SA3AllN/Main.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in zero-Mathlib Lean 4.35.0 (12/12 audited theorems strictly within [propext, Classical.choice, Quot.sound], 5 choice-free, zero sorry, zero native_decide) with independent exact-integer Python oracle (27,624 atoms + 149,539 lifts for N=1..12, 0 hygiene violations across 26 Lean files), AdversarialTests.lean (non-vacuity at N=1000 and negative rejection of nonzero 3-AP moments and overdensity singletons), and permanent Software Heritage snapshot swh:1:snp:998a737f192b636612029b606391dc8d96072791 (doi: null). Scope boundaries: Erdos Problem #142 remains OPEN worldwide (0/2,000 grand Mega-Atlas problems retired); proves a lower bound on the Round-3 LP relaxation SA_3(H_3(N)) and does not determine whether 952/2475 is the exact asymptotic limit or affect higher rounds r >= 4 or Lasserre SDP relaxations. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-sa3-952-alln-lean4 && sha256sum -c CHECKSUMS.sha256 && lake build && lake env lean VerifyAxioms.lean && python3 verify_sa3_allN_oracle.py
```
