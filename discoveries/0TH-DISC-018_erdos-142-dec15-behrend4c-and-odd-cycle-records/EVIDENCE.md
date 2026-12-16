# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-018`

**Title:** Erdős Problem #142 (Dec 15, 2026): Behrend 4c Record (C_4c < 2.505332615) and Infinite Odd-Cycle Shannon-Capacity Family C_{16j+9} + Four 15-Decimal Records (C_25, C_41, C_57, C_73)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Additive Combinatorics / Information Theory / Zero-Error Graph Capacity / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-atlas |
| Branch / Ref | `main` @ `9d3610014b0aae134d8924780e56b1150e3b51b1` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/README.md` (from `README.md@2026-12-15`) |
| Snapshot SHA-256 | `20d1c098885349895ca21d0242e7d54ff3c9f3ed263ae118a260e96807fef2b3` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/pdfs/Donahue_2026_behrend_4c_world_record.pdf` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/behrend_4c_world_record/dist/Donahue_2026_behrend_4c_world_record.pdf`) |
| Snapshot SHA-256 | `839e60fada4bc59c97182baded2ac97c08eb1bccb44a29d0cbf08397fae79e26` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/pdfs/Donahue_2026_odd_cycle_infinite_family.pdf` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/odd_cycle_infinite_family/dist/Donahue_2026_odd_cycle_infinite_family.pdf`) |
| Snapshot SHA-256 | `2d08d3ab13685e567deda09e085ac975a9b6502e1c01f2e546ea65f71ef7d41d` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/audits/behrend_4c_world_record_axioms.txt` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/behrend_4c_world_record/lean/VerifyAxioms.lean`) |
| Snapshot SHA-256 | `1ad4dfd5a5b4be2773db9dcb6a02d0e8f9f1b726b13f888c6369077a3bf11f17` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/audits/odd_cycle_infinite_family_axioms.txt` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/odd_cycle_infinite_family/lean/VerifyAxioms.lean`) |
| Snapshot SHA-256 | `02e667b58af17281bdaf00579e69ff417369f498ad7e28535a9b163aca8c137d` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/receipts/behrend_4c_VERIFICATION_RECEIPT.txt` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/behrend_4c_world_record/VERIFICATION_RECEIPT.txt`) |
| Snapshot SHA-256 | `bf2fe29974c9b65263562d742dcf25a634dff8debfd588a53ce3e5bea8a1aac9` |
| Frozen Snapshot | `discoveries/0TH-DISC-018_erdos-142-dec15-behrend4c-and-odd-cycle-records/receipts/odd_cycle_VERIFICATION_RECEIPT.txt` (from `https://github.com/0thernes/erdos-142-atlas@9d3610014b0aae134d8924780e56b1150e3b51b1:lab/odd_cycle_infinite_family/VERIFICATION_RECEIPT.txt`) |
| Snapshot SHA-256 | `690eb00ba1c531fdf7f5448c9a35ada1467ff9d1fe10632cae8a2d759a1a7b21` |

## Summary

Two machine-checked Dec 15, 2026 suites integrated into erdos-142-atlas@9d361001 (Appendix V + rebuilt 10-format academic pack and ERDOS_142_ATLAS.xml, 17/17 checks PASS) and synced with erdos-142-state-of-the-frontier@c6536067 (verify.py EXIT 0) and the canonical redirect on erdos142-subquarter-ghost-and-spec@4de8ff54 -> erdos142-subquarter-ghost-erdos160 (DOI 10.5281/zenodo.25225171): (1) behrend_4c_world_record proves C_4c < 2.505332615 (C_nat < 2.085826309, lambda = 72564793/125000000 = 0.580518344, n = 49152, pieces = 20, step = 22, kappa = 67/10000), strictly improving on [Gu2026] (teorth/optimizationproblems PR #840, 2.505333822*) by Delta C_4c = -1.207e-6 via affine slope envelope, 1,340-breakpoint linear S-proxy (eps_m = 1/500), and split one-sided chi-triangle loss; verified by exact Python Fraction certifier (verify.py --controls EXIT 0, 3/3 tamper rejections) and strictly constructive zero-Mathlib Lean 4.35.0 (11/11 declarations in [propext, Quot.sound], zero Classical.choice, leanchecker --fresh Solution EXIT 0); (2) odd_cycle_infinite_family proves universally for all j >= 1 (n = 16j+9, M_k = (n^2-n-8)/16) that alpha(C_n^{box 16}) >= (M_k^4 + 6 M_k^2 - 16 M_k + 14) n^8 > (M_k n^2)^4, beating Codenotti-Gerace-Resta (2003) Theorem 1 across infinitely many odd cycles, plus four 15-decimal machine-checked Shannon-capacity lower bounds: Theta(C_25) >= 12.344900235675682 (p=144, T3c->T3c->C4b, improving on our earlier Wolfram MathWorld-cited 12.344196091426841), Theta(C_41) >= 20.356925009821411 (p=432), Theta(C_57) >= 28.362024696562072 (p=1296), and Theta(C_73) >= 36.364873243254030 (p=1296) in zero-Mathlib Lean 4.35.0 (5/5 theorems in [propext, Classical.choice, Quot.sound], leanchecker --fresh Solution EXIT 0) and exact integer Python verification (verify.py --controls EXIT 0, 2/2 tamper rejections). Live public receipts: teorth/optimizationproblems PR #860 (OPEN, MERGEABLE, cross-linked on PR #857); standalone release 0thernes/erdos-142-behrend-4c-world-record v1.0.0 @ b321de3d with GREEN Ubuntu CI run 49571752468; standalone release 0thernes/erdos-142-odd-cycle-infinite-family v1.0.0 @ 88d41dbb with GREEN Ubuntu CI run 49571792749.

## Verification Boundary (Honest Epistemic Scope)

Both Lean 4.35.0 suites compile with zero Mathlib, zero sorry, zero admit, zero native_decide, and zero custom axioms, and pass lake env leanchecker --fresh Solution (EXIT 0). For behrend_4c_world_record, the discrete carry-exclusion lemmas, 17 geometry/concavity/chord inequalities, and exact 10-term atanh Taylor log conversion are kernel-checked in Lean 4 (11/11 strictly constructive [propext, Quot.sound]), the 49,152-bin rational integration and 1,340-breakpoint sweep run in exact Python Fraction arithmetic (3/3 adversarial controls rejected), and the continuous Fubini/Green-Wolf measure-theoretic reduction is prose-checked in the manuscript. For odd_cycle_infinite_family, all five theorems (universal infinite family + all four 15-decimal records) are proved end-to-end in Lean 4 ([propext, Classical.choice, Quot.sound]). Manuscripts are unrefereed, AI assistance is disclosed, companion Zenodo Preprint DOI 10.5281/zenodo.25269951 (Concept 10.5281/zenodo.25269950) published live for erdos-142-odd-cycle-infinite-family (ProofXiv C1 b003bef9-7d5a-46fb-ba5a-15ed6a5c77fe; AIProofWatch 02df729b-a51f-4bcb-992b-6823d4ab6e62; behrend_4c_world_record also accepted ProofXiv C1 5ee3f591-0dbf-48de-bead-c4f384b6aff2), and Erdos Problem #142 remains strictly open.
