# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-046`

**Title:** Erdős Problem #142 December 15 Final Closures: 13,795-Instance AG(3,5)=70 LRAT (288.63 GB, 1.768B RUP), prime_thresholds p<=31 LRAT, Q9 N=101..103 Exact Gap Closure, D-Flow Exact beta_6(10)=17/26 & D=9..13, DeepMind formal-conjectures PR #10614, and 3 Official Palomar Preflight Passes  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Additive Combinatorics / SAT Proof Certification / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Branch / Ref | `main` @ `4fbe48261c0cda95e7c22597be295b9bec001a76` |
| Frozen Snapshot | `discoveries/0TH-DISC-046_erdos-142-dec15-lrat-dflow-q9-deepmind-closures/AG35_70_LRAT_CERTIFICATES.txt` (from `https://github.com/0thernes/erdos-142-atlas@4fbe48261c0cda95e7c22597be295b9bec001a76:lab/h5_five/LRAT_CERTIFICATES_70.txt`) |
| Snapshot SHA-256 | `474532361ef9cc1db87ed659ee4ab8bb9a2fc065de239cd56f66f1b233c9f891` |
| Frozen Snapshot | `discoveries/0TH-DISC-046_erdos-142-dec15-lrat-dflow-q9-deepmind-closures/PRIME_THRESHOLDS_LRAT_CERTIFICATES.txt` (from `https://github.com/0thernes/erdos-142-atlas@4fbe48261c0cda95e7c22597be295b9bec001a76:lab/prime_thresholds/LRAT_CERTIFICATES.txt`) |
| Snapshot SHA-256 | `fc822b9b45fa4d47d1d33077cabd1e6c3ef1564d6d92247e67907607f470a8c8` |
| Frozen Snapshot | `discoveries/0TH-DISC-046_erdos-142-dec15-lrat-dflow-q9-deepmind-closures/tail_logconcavity_101_103_dual.csv` (from `https://github.com/0thernes/erdos-142-frontier-dossier@6a296d02120ffc5a753f67b33d9cdc61cfbfbdfd:tsotchke-bridge/results/tail_logconcavity_101_103_dual.csv`) |
| Snapshot SHA-256 | `6c2967708458a967f29a7fbc38a127473892c4433eca82376e1c430ace8f7e73` |
| Frozen Snapshot | `discoveries/0TH-DISC-046_erdos-142-dec15-lrat-dflow-q9-deepmind-closures/dflow_k6_k5_highram_2026-12-15.txt` (from `https://github.com/0thernes/erdos-142-frontier-dossier@6a296d02120ffc5a753f67b33d9cdc61cfbfbdfd:tsotchke-bridge/results/dflow_k6_k5_highram_2026-12-15.txt`) |
| Snapshot SHA-256 | `4a231876f6def9c186ee92685a6e467485ad9471735d712dd1d222a12eb21e5b` |
| Frozen Snapshot | `discoveries/0TH-DISC-046_erdos-142-dec15-lrat-dflow-q9-deepmind-closures/PROJECTFORTY2_PROVE2ME_MAZZOTTA_FORENSIC_AUDIT_2026-12-15.md` (from `https://github.com/0thernes/erdos-142-atlas@4fbe48261c0cda95e7c22597be295b9bec001a76:docs/PROJECTFORTY2_PROVE2ME_MAZZOTTA_FORENSIC_AUDIT_2026-12-15.md`) |
| Snapshot SHA-256 | `f4ef816956184790dfe5e9e3de9d22090978166ca2e6e4f10993240b1741f07f` |

## Summary

Archives six December 15, 2026 verified closures across erdos-142-atlas@4fbe4826, erdos-142-frontier-dossier@6a296d0, erdos-142-state-of-the-frontier@8fb845a, and upstream PRs: (1) Complete 13,795/13,795 CaDiCaL LRAT UNSAT certification of r_5(AG(3,5)) = 70 across all 5 placements of all 4 surviving |B|=54 profiles (288.63 GB / 268.81 GiB of LRAT streams, 1,767,981,030 pure-RUP steps, 0 RAT steps, 1,672,036,501 deletions, 0 failures, 4/4 controls PASS, pairs_sha256=71663629... matching OrbitCover5Data.reps6); (2) Independent C++20 LRAT UNSAT verification of prime_thresholds for all 9 primes p in {5,7,11,13,17,19,23,29,31} (1,408,029 LRAT lines, 1,095,555 pure-RUP steps, 4/4 controls PASS; crediting Deldor14/open-math-agents PR #1 for prior finite DRAT); (3) Q9 exact dual-algorithm (RTL == LTR) log-concavity counts closing the N=101..103 gap (zero remaining gaps in N=1..104); (4) High-RAM bounded-difference D-flow strike proving exact beta_6(10) = 17/26 (45,999,092 states, 51,115,562 edges) plus beta_6(9) <= 17/25, beta_6(11) <= 15/23, beta_6(12) <= 13/20, and beta_6(13) <= 13/20; (5) Live upstream PR google-deepmind/formal-conjectures#10614 (Real.ExpLogExpr Hardy-field AST + poly(log N) variants, cla/google green, --wfail & 48/48 tests PASS) alongside live teorth/optimizationproblems PRs #857 and #860 and 3/3 official PalomarRegistry/PalomarSubmission full mechanical preflight passes (runs 49585227623, 49586089307, 49588200886: trust_level=high, con-ron + nanoda accepted); and (6) Primary-source forensic cross-audit of ProjectForty2, Prove2Me, and Mazzotta (2020). Erdos Problem #142 remains open.

## Verification Boundary (Honest Epistemic Scope)

LRAT proof checking (lrat_check.cpp), dual-algorithm OpenMP log-concavity counting, and flat-table D-flow potential verification are standalone C++20 verifiers with explicit positive/negative controls outside the Lean kernel; Lean 4 theorems are checked by Lean 4.35.0/4.34.1 + leanchecker + Palomar con-ron/nanoda. Not externally peer reviewed, AI assistance disclosed, and Erdos Problem #142 remains open.
