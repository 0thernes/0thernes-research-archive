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
| Pinned Git Submodule | `repos/erdos142-mrst-all-prime` @ `bc1decf57c303804575d6f3299f13d32f3135555` |
| GitHub Release | https://github.com/0thernes/erdos142-mrst-all-prime/releases/tag/v1.0.2 |
| Frozen Archived PDF | `papers/0TH-2026-048_erdos142-mrst-all-prime/MRST_Conjecture_4_2_AllPrime.pdf` |
| Frozen PDF SHA-256 | `83373d2dbd5b3d304178620f6b0d57115f7c79e689014f2a9a6ebfac429f5643` |
| arXiv / Source Bundle SHA-256 | `ed89b28a13e6476c9744146dcbf0b50bc46e65be38bb18015e8bcc11c2ae3741` |
| CI Verification Run | https://github.com/0thernes/erdos142-mrst-all-prime/actions/runs/49718530796 |
| Software Heritage SWHID | `swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266974 |

## Core Result

End-to-end zero-Mathlib Lean 4.35.0 proof of complete residue-class rigidity, MRST Conjecture 4.2 (w_2(p; p+2) = p(p-1) + 3, tau_p(m+s) = p-1+s, r_p(m+2) = r_p(m+3) = (p-1)^2), and exact extremal minimal transversal counts (p, 1+p(p-1), 2p+(p-2)p^2) for all primes p >= 29, together with pure-kernel BlockCert decision-tree refutations for p = 5 (854 DFS nodes) and p = 7 (4,906 DFS nodes) and explicit non-class witnesses at (5,1), (5,2), and (7,2).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib zero-bv_decide Palomar v0.4 formalization (10 Lean files, 7 Palomar targets in Solution.lean checked against Challenge.lean placeholders, 0 sorry in proofs, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; PASSED official Palomar Registry bubblewrap run 49585909545 [Lean default kernel, con-ron, nanoda], submission vz1n14clcse3; all 7 automated editorial items addressed at bc1decf57c30; local checks also ran leanchecker, leanchecker-paranoid, con-leche 59,389 decls, con-ron 59,389 decls, nanoda_bin 60,822 decls; 6/6 exact Python oracle; live GREEN Ubuntu CI 49718530796)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Proves MRST Conjecture 4.2 inside Lean 4.35.0 unconditionally for all primes p >= 29 and p in {5, 7} (passed official Palomar Registry bubblewrap verification run 49585909545, submission vz1n14clcse3; all 7 editorial review items addressed in bc1decf57c30); the five intermediate primes {11, 13, 17, 19, 23} are certified externally by Deldor14 DRAT traces (https://github.com/Deldor14/open-math-agents/pull/1, not bundled here) rather than inside this Lean kernel. Live published Zenodo DOI 10.5281/zenodo.25266974 (Concept 10.5281/zenodo.25266973) verified on ORCID 0009-0006-8168-9648 and OpenAIRE (od______2659::40e25947f7c3f91db3572ecd5f70950c); permanent Software Heritage full snapshot swh:1:snp:cdd214c57e42237f5ed5fde5dc6d793e8c85207a archived (request #2766143; refreshed 2026-12-16 snapshot swh:1:snp:27a9cbe7dc45072256da80d5252baa1818f9659a). Companion Zenodo Preprint DOI 10.5281/zenodo.25244204 (Concept 10.5281/zenodo.25244203) published live with ORCID 0009-0006-8168-9648. Erdos Problem #142 remains strictly OPEN. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-mrst-all-prime && lake build MRST Solution VerifyAxioms && lake env lean VerifyAxioms.lean && python3 scripts/oracle_verify.py
```
