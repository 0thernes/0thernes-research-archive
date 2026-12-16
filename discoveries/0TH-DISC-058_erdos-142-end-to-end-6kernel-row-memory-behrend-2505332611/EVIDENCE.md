# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-058`

**Title:** Erdős Problem #142 (Dec 15, 2026): End-to-End 6-Kernel Lean 4.35 + Mathlib Four-Region Row-Memory Behrend-Roth World Record r_3(N) >= N 2^(-2.505332611 sqrt(log2 N)) & (0.58051834 m)^n  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Additive Combinatorics / Measure Theory / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Branch / Ref | `main` @ `73577b9beafc6478c697592a27cc4ff2bc8fd26e` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/README.md` (from `README.md@2026-12-15`) |
| Snapshot SHA-256 | `2ff6b8b26bb530ff1ae229cc876a8d6837c0d498b5a6993a125554848abc69b6` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/pdfs/Donahue_2026_EndToEnd_6Kernel_Lean4_RowMemoryBehrend_2505332611.pdf` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/omni_end_to_end_row_memory_behrend_2505332611/paper/main.pdf`) |
| Snapshot SHA-256 | `479005cc61bf9a223f3d78e81c9ca8f4b1834f11928292b0307d1ca771da443e` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/audits/RowMemoryBehrend_AXIOMS.txt` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/omni_end_to_end_row_memory_behrend_2505332611/AXIOMS.txt`) |
| Snapshot SHA-256 | `c2987f073f0740ce367b1056f44a5bee408b10db92c839c97ad827f457a1759d` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/receipts/MULTI_KERNEL_AUDIT.json` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/omni_end_to_end_row_memory_behrend_2505332611/MULTI_KERNEL_AUDIT.json`) |
| Snapshot SHA-256 | `49ae1f6950b3959cd326e77ed2950c1ddec3bf4945b8678ad2f6b3a8dac74cf2` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/receipts/oracle_receipt.json` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/omni_end_to_end_row_memory_behrend_2505332611/oracle_receipt.json`) |
| Snapshot SHA-256 | `1aa2ed284202417a3cd89de41a76983425d3b7e655bcf0372f86edcf06e35a32` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/receipts/behrend_4c_world_record_MULTI_KERNEL_AUDIT.json` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/behrend_4c_world_record/lean/MULTI_KERNEL_AUDIT.json`) |
| Snapshot SHA-256 | `30c150a84c0b74376d17b530828ac29a6c7d7116475db96a4652b3e128e2d224` |
| Frozen Snapshot | `discoveries/0TH-DISC-058_erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611/receipts/odd_cycle_infinite_family_MULTI_KERNEL_AUDIT.json` (from `https://github.com/0thernes/erdos-142-atlas@73577b9beafc6478c697592a27cc4ff2bc8fd26e:lab/odd_cycle_infinite_family/lean/MULTI_KERNEL_AUDIT.json`) |
| Snapshot SHA-256 | `d68bdc1e9be88cc2833c933fa972ffe48298bea228aab77827f0531d2bcd3c03` |

## Summary

Unconditional end-to-end Lean 4.35.0 + Mathlib formalization (RowMemoryBehrend, 14,905 lines across 37 files, autoImplicit=false, 0 sorry, 0 admit, 0 custom axiom, 0 native_decide/bv_decide, 23/23 audited declarations strictly in [propext, Classical.choice, Quot.sound]) proving directly on verbatim Mathlib rothNumberNat, ThreeAPFree, Finset.Icc, and ZMod: (1) r_3(N) >= N * 2^(-2.505332611 * sqrt(log2 N)) (behrend_row_memory_rothNumberNat, behrend_row_memory_Icc_ThreeAPFree), strictly surpassing 0TH-DISC-018 (2.505332615* Python), Alex Gu PR #840 (2.505333822* Python), 0TH-DISC-019 (2.5053376 Lean), ZachL111 (2.5053379476), and Strijker (2.50735); (2) r_3(N) >= N * exp(-2.085826218 * sqrt(log N)) (behrend_row_memory_natLog); and (3) r_3((Z/mZ)^n) >= (0.58051834 * m)^n for every odd m >= 3 (behrend_row_memory_odd_modulus). Audited 6/6 PASS across all six operational Lean 4.35.0 kernels (lean 9.44s, leanchecker 36/36 modules 1206.26s, leanchecker-paranoid 36/36 modules 1506.38s, con-leche --verified 44,107 decls 729.85s, con-ron --verified 44,107 decls 367.17s, Rust nanoda_bin 46,018 decls strict axioms 1259.46s on the full 403.8 MB / 7,680,490-line Mathlib + certificate proof closure), alongside 6/6 PASS audits on lab/behrend_4c_world_record/lean and lab/odd_cycle_infinite_family/lean, plus zero-float Python oracle verify_row_memory_exact.py (3/3 negative controls rejected). Caught and fixed a genuine missing factor of n=24,576 in WitnessChecks.checkWRow during BridgeCore formalization. Published in erdos-142-atlas@73577b9b (source beb6fd87, 10-format pack rebuilt with 888 findings / 335 bounds / 18/18 --strict-current PASS), erdos-142-state-of-the-frontier@648e80e (verify.py PASS), and erdos-142-frontier-dossier@f5c81d6 (1,473/1,473 checksums PASS).

## Verification Boundary (Honest Epistemic Scope)

All 23 audited declarations of RowMemoryBehrend compile end-to-end in Lean 4.35.0 + Mathlib with autoImplicit=false, 0 sorry, 0 admit, 0 custom axiom, and 0 native_decide/bv_decide strictly within [propext, Classical.choice, Quot.sound], directly on verbatim Mathlib rothNumberNat, ThreeAPFree, Finset.Icc, and ZMod, verified across 6/6 operational Lean 4.35.0 kernels (with honest Windows lean4lean.exe .olean header probe recorded) and corroborated by zero-float Python fractions.Fraction replay (3/3 negative controls rejected). Asymptotic thresholds N_0 are non-explicit existence bounds. Companion Python-assisted certificates 0TH-DISC-051 (2.505332603*) and 0TH-DISC-053 (2.505332346*) attain tighter numerical exponents without yet formalizing the full Haar-measure transfer to Mathlib rothNumberNat end-to-end in Lean 4. Manuscript is unrefereed, AI assistance is disclosed, no external DOI is claimed for the newly frozen PDF, and Erdos Problem #142 remains strictly open.
