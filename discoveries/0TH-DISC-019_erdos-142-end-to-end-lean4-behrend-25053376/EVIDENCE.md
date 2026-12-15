# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-019`

**Title:** Erdős Problem #142 (Dec 15, 2026): End-to-End Lean 4 + Mathlib Behrend-Roth World Record r_3(N) >= N 2^(-2.5053376 sqrt(log2 N)) & (0.580517 m)^n, 5-Kernel Audits, and Global Literature Closures  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Additive Combinatorics / Measure Theory / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Branch / Ref | `main` @ `e0200d967bded6bac1b1ef0f9649d813cf3a6b33` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/README.md` (from `README.md@2026-12-15`) |
| Snapshot SHA-256 | `5b905953a61418813ca3102b2704969ec24a387d6e14f07a76c187d7219e29d1` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/pdfs/Donahue_2026_EndToEnd_Lean4_Behrend_25053376.pdf` (from `https://github.com/0thernes/erdos-142-atlas@e0200d967bded6bac1b1ef0f9649d813cf3a6b33:lab/omni_end_to_end_behrend_25053376/paper/main.pdf`) |
| Snapshot SHA-256 | `426d87ec3e5d5626a5a9547219c7ecc583c6cc90f4bb2c9359dee2283912fa83` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/audits/SignedTowerBehrend_AXIOMS.txt` (from `https://github.com/0thernes/erdos-142-atlas@e0200d967bded6bac1b1ef0f9649d813cf3a6b33:lab/omni_end_to_end_behrend_25053376/AXIOMS.txt`) |
| Snapshot SHA-256 | `b911a1105226024927d802114ccc3e7f8c6f6fcea1067235c5916b5e63d82c17` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/receipts/oracle_receipt.json` (from `https://github.com/0thernes/erdos-142-atlas@e0200d967bded6bac1b1ef0f9649d813cf3a6b33:lab/omni_end_to_end_behrend_25053376/oracle_receipt.json`) |
| Snapshot SHA-256 | `a05a38c854715f00b11996ce8c2de5463bef47187b4790c7bcb4c74c00690273` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/receipts/five_kernel_audit_zero_mathlib.json` (from `https://github.com/0thernes/erdos-142-atlas@e0200d967bded6bac1b1ef0f9649d813cf3a6b33:lab/omni_end_to_end_behrend_25053376/audits/five_kernel_audit_zero_mathlib.json`) |
| Snapshot SHA-256 | `a7769db2bd7cece565a2c0fd104d78831e3b3e4fb0dec37820942ec1901f3fa8` |
| Frozen Snapshot | `discoveries/0TH-DISC-019_erdos-142-end-to-end-lean4-behrend-25053376/receipts/swh_save_receipts_dec15.json` (from `https://github.com/0thernes/erdos-142-atlas@e0200d967bded6bac1b1ef0f9649d813cf3a6b33:lab/omni_end_to_end_behrend_25053376/audits/swh_save_receipts_dec15.json`) |
| Snapshot SHA-256 | `4242cc8c146b823b57624d7fcf57541ac386fa5e767d56299aab861f1b19375e` |

## Summary

Unconditional end-to-end Lean 4.34.1 + Mathlib (d13f23b7) formalization (SignedTowerBehrend, 5,694 lines across 14 files, 8,938/8,938 build jobs, 0 sorry, 0 admit, 0 custom axiom, 0 native_decide/bv_decide, 18/18 audited declarations strictly in [propext, Classical.choice, Quot.sound]) proving directly against verbatim Mathlib rothNumberNat, ThreeAPFree, Finset.Icc, and ZMod: (1) r_3(N) >= N * 2^(-2.5053376 * sqrt(log2 N)) (behrend_signed_tower_rothNumberNat, behrend_signed_tower_Icc_ThreeAPFree), strictly surpassing both dhrstrijker 2026 (prior #1 end-to-end Lean 2.50735) and ZachL111 2026 (Python M=32,000 record 2.5053379476); (2) r_3(N) >= N * exp(-2.0858304 * sqrt(log N)) (behrend_signed_tower_natLog); and (3) r_3((Z/mZ)^n) >= (0.580517 * m)^n for every odd m >= 3 (behrend_signed_tower_odd_modulus, beating Strijker 0.58002*m). Enabled by four proof-architectural advances: seam-free shifted torus coordinates, compactness-free structural Lemma 4, explicit 7(d+1)*delta linear margin stability, and derivative-free integral chord-error with sharp four-regime curvature max kappa < 4/5 (6.25x tighter than 5) certifying 32,776 pure-kernel decide checks over a depth-13 NTree at M=8192 with zero Nat.gcd. Published in erdos-142-atlas@e0200d96 (source 8d5aa135, 10-format pack rebuilt with 887 findings / 334 bounds / 18/18 --strict-current PASS), erdos-142-state-of-the-frontier@cd3f8198 (verify.py PASS), and erdos-142-frontier-dossier@cb86854a (1,449/1,449 checksums PASS), together with 5-kernel audits of 0TH-DISC-015 zero-Mathlib suites (8,709 decls, 0 errors), YaelDillies/apap APAP.FiniteField.ff clean axiom audit (7,170/7,170 jobs, 14 latent sorry-backed positivity tactics documented), live external platform audit (CubeJerry/open-math-agents, Cairn C-58, Prove2Me, TheoremRadar PALOMAR-2026-12-07-000031, Ulam, ProjectForty2), and 4/4 Software Heritage Save Code Now HTTP 200 receipts.

## Verification Boundary (Honest Epistemic Scope)

All 18 audited public declarations of SignedTowerBehrend compile end-to-end in Lean 4.34.1 + Mathlib d13f23b7 with autoImplicit=false, 0 sorry, 0 admit, 0 custom axiom, and 0 native_decide/bv_decide, strictly within [propext, Classical.choice, Quot.sound], directly on verbatim Mathlib rothNumberNat, ThreeAPFree, Finset.Icc, and ZMod, independently corroborated by zero-float Python fractions.Fraction replay (verify_signed_tower_8192.py PASS, witness_sha256 1b74e17a03b94ed9...). The asymptotic thresholds N_0 are non-explicit existence bounds. Companion exact-rational Python certificate 0TH-DISC-018 (behrend_4c_world_record, C_4c < 2.505332615) attains a tighter numerical exponent without yet formalizing the full Haar-measure transfer to Mathlib rothNumberNat end-to-end in Lean 4. Manuscript is unrefereed, AI assistance is disclosed, no external DOI is claimed for the newly frozen PDF, and Erdos Problem #142 remains strictly open.
