# Evidence & Falsification Dossier — `0TH-2026-048`

**Title:** An End-to-End Zero-Mathlib Lean 4 Proof of MRST Conjecture 4.2 (w_2(p; p+2) = p(p-1) + 3) for All Primes p >= 29 and Kernel-Verified Small Primes p in {5, 7}  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-mrst-all-prime |
| Pinned Git Submodule | `repos/erdos142-mrst-all-prime` @ `9cb05ccbd6627efda442499a544c0402c5e702cd` |
| GitHub Release | https://github.com/0thernes/erdos142-mrst-all-prime/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-048_erdos142-mrst-all-prime/MRST_Conjecture_4_2_AllPrime.pdf` |
| Frozen PDF SHA-256 | `83373d2dbd5b3d304178620f6b0d57115f7c79e689014f2a9a6ebfac429f5643` |
| arXiv / Source Bundle SHA-256 | `ed89b28a13e6476c9744146dcbf0b50bc46e65be38bb18015e8bcc11c2ae3741` |
| CI Verification Run | https://github.com/0thernes/erdos142-mrst-all-prime/actions/runs/49573144020 |
| Software Heritage SWHID | `swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

End-to-end zero-Mathlib Lean 4.35.0 proof of complete residue-class rigidity, MRST Conjecture 4.2 (w_2(p; p+2) = p(p-1) + 3, tau_p(m+s) = p-1+s, r_p(m+2) = r_p(m+3) = (p-1)^2), and exact extremal minimal transversal counts (p, 1+p(p-1), 2p+(p-2)p^2) for all primes p >= 29, together with pure-kernel BlockCert decision-tree refutations for p = 5 (854 DFS nodes) and p = 7 (4,906 DFS nodes) and explicit non-class witnesses at (5,1), (5,2), and (7,2).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib zero-bv_decide Palomar v0.4 formalization (10 Lean files, 7 Palomar targets in Solution.lean, 0 sorry, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; verified across 5 independent kernels: lean, leanchecker, leanchecker-paranoid, con-leche --verified 59,389 decls, con-ron --verified 59,389 decls, nanoda_bin 60,822 decls; 6/6 exact Python oracle; live GREEN Ubuntu GitHub Actions CI 49573144020; PASSED official Palomar Registry bubblewrap multi-kernel verification run 49585909545, submission vz1n14clcse3)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Proves MRST Conjecture 4.2 inside Lean 4.35.0 unconditionally for all primes p >= 29 and p in {5, 7} (passed official Palomar Registry bubblewrap verification run 49585909545, submission vz1n14clcse3); the five intermediate primes {11, 13, 17, 19, 23} are certified externally by Deldor14 DRAT traces (p <= 31) and standalone Rust RUP/RAT checking rather than inside this Lean kernel. Permanent Software Heritage full snapshot swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a archived (request #2766143); Zenodo draft 25244204 saved with reserved DOI 10.5281/zenodo.25244204 awaiting manual depositor publish (doi stays null until published). Erdos Problem #142 remains strictly OPEN. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-mrst-all-prime && lake build MRST Solution VerifyAxioms && lake env lean VerifyAxioms.lean && python3 scripts/oracle_verify.py
```
