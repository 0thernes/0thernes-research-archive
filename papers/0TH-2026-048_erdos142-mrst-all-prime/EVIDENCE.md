# Evidence & Falsification Dossier — `0TH-2026-048`

**Title:** An End-to-End Zero-Mathlib Pure-Kernel Lean 4.36.0 Proof of MRST Conjecture 4.2 (w_2(p; p+2) = p(p-1) + 3) for All Primes p >= 5  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification  
**Version / Date:** `v2.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-mrst-all-prime |
| Pinned Git Submodule | `repos/erdos142-mrst-all-prime` @ `421a3e4a8e0f25bded2e87e986206af2c06a62f7` |
| GitHub Release | https://github.com/0thernes/erdos142-mrst-all-prime/releases/tag/v2.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-048_erdos142-mrst-all-prime/MRST_Conjecture_4_2_AllPrime.pdf` |
| Frozen PDF SHA-256 | `3ef48f8a6471de0a729aa5d1d38e6ba1308176c9017977ffcc5298ebc1981af0` |
| arXiv / Source Bundle SHA-256 | `fe00fe23183b27239dd5585b9bd766ad65a8f1c68913a7d3c9d9aaf614c002f1` |
| CI Verification Run | https://github.com/0thernes/erdos142-mrst-all-prime/actions/runs/51112775944 |
| Software Heritage SWHID | `swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266974 |

## Core Result

Complete end-to-end zero-Mathlib pure-kernel Lean 4.36.0 proof of MRST Conjecture 4.2 (w_2(p; p+2) = p(p-1) + 3, tau_p(m+s) = p-1+s for 0 <= s <= 3, r_p(m+2) = r_p(m+3) = (p-1)^2) for EVERY prime p >= 5 with zero external SAT gaps: 100% algebraic complete residue-class rigidity for all primes p >= 23 (closing p = 23 without search), algebraic run-pruning plus 34 sharded WordTrie pure-kernel certificates (decide +kernel, zero native_decide) for p in {11, 13, 17, 19}, BlockCert decision trees for p in {5, 7}, exact minimal transversal counts for p >= 29, and explicit non-class exceptions at (5,1), (5,2), and (7,2).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure zero-Mathlib Lean 4.36.0 Palomar formalization (48 Lean files, 7,904 lines, 9 Palomar targets in Solution.lean checked against Challenge.lean, 0 sorry, 0 custom axioms, 0 native_decide, 0 bv_decide, 0 SAT dependencies, strictly within [propext, Classical.choice, Quot.sound]; independent lake env leanchecker --fresh Solution exit 0; 6/6 exact Python oracle; live GREEN Ubuntu CI 51112775944; prior v1.0.0 also passed official Palomar Registry bubblewrap run 49585909545, submission vz1n14clcse3)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Proves MRST Conjecture 4.2 unconditionally inside the pure zero-Mathlib Lean 4.36.0 kernel for EVERY prime p >= 5 (all 9 Palomar targets in Solution.lean match Challenge.lean byte-for-byte, axioms strictly within [propext, Classical.choice, Quot.sound], zero native_decide/bv_decide/SAT, independent lake env leanchecker --fresh Solution exit 0, 6/6 exact Python oracle, and live Ubuntu CI run 51112775944; independent CaDiCaL SAT scripts remain strictly as external cross-checks). Prior v1.0.0 (p >= 29 and p in {5, 7}) passed official Palomar Registry bubblewrap run 49585909545 (vz1n14clcse3) and holds Zenodo DOI 10.5281/zenodo.25266974 (Concept 10.5281/zenodo.25266973) and SWH snapshot swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a. Erdos Problem #142 remains strictly OPEN worldwide. Preprint not peer reviewed; AI assistance disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-mrst-all-prime && python3 scripts/check_targets.py && lake build MRST Solution VerifyAxioms && lake env lean VerifyAxioms.lean > fresh.txt && python3 scripts/check_targets.py fresh.txt && lake env leanchecker --fresh Solution && python3 scripts/oracle_verify.py && sha256sum --strict -c CHECKSUMS.sha256
```
