# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-053`

**Title:** Signed One-Sided Second-Order Memory and Decoupled Sigma-Asymmetric Torus Certification for the Behrend Constant 4c (C_4c < 2.505332346, C_nat < 2.085826)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Additive Combinatorics / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric |
| Branch / Ref | `main` @ `febcccef2cf25cbdfd5fcc5c0aaf8d6cf85f99c0` |
| Frozen Snapshot | `discoveries/0TH-DISC-053_erdos-142-behrend-4c-signed-asymmetric/README.md` (from `https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric@febcccef2cf25cbdfd5fcc5c0aaf8d6cf85f99c0:README.md`) |
| Snapshot SHA-256 | `72a38a8131da38fa6db67bde132e491e322494d2698da03e06864ad296a54e3f` |
| Frozen Snapshot | `discoveries/0TH-DISC-053_erdos-142-behrend-4c-signed-asymmetric/VERIFICATION_RECEIPT.txt` (from `https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric@febcccef2cf25cbdfd5fcc5c0aaf8d6cf85f99c0:VERIFICATION_RECEIPT.txt`) |
| Snapshot SHA-256 | `c9a9e814533b5abc9fec705419059044be5f2936e336f3593a4514bee84d9c0b` |
| Frozen Snapshot | `discoveries/0TH-DISC-053_erdos-142-behrend-4c-signed-asymmetric/CHECKSUMS.sha256` (from `https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric@febcccef2cf25cbdfd5fcc5c0aaf8d6cf85f99c0:CHECKSUMS.sha256`) |
| Snapshot SHA-256 | `10c514e89c55ba5e796f2952214afe422112c4c26f815343e4ac30203a24d4f4` |
| Frozen Snapshot | `discoveries/0TH-DISC-053_erdos-142-behrend-4c-signed-asymmetric/Donahue_2026_behrend_4c_signed_asymmetric.pdf` (from `https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric/releases/download/v1.0.0/Donahue_2026_behrend_4c_signed_asymmetric.pdf`) |
| Snapshot SHA-256 | `f6232eb7e33b35476212b842ae320efc4acdccf31c73906eaa411a61adda5656` |
| Frozen Snapshot | `discoveries/0TH-DISC-053_erdos-142-behrend-4c-signed-asymmetric/MULTI_KERNEL_AUDIT.json` (from `https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric@febcccef2cf25cbdfd5fcc5c0aaf8d6cf85f99c0:lean/MULTI_KERNEL_AUDIT.json`) |
| Snapshot SHA-256 | `6c9629bea712770700885a298c7fa42d885d77b9d1021bb22eea0961ac0079eb` |

## Summary

New Behrend 4c world record C_4c < 2.505332346 (12-dec 2.505332345002) and C_nat < 2.085825997 (< 2.085826) with certified volume growth rate lambda = 145129603/250000000 = 0.580518412 (floor(10^12 G_hat(T)) = 580518420292), surpassing Kawane [Kaw2026b] (2.505332492*, PR #865) by -1.46e-7 (+3.70e-8 in lambda) and even beating Kawane uncertified G_hat(T) (0.580518397616) by +1.44e-8. Combines signed one-sided second-order memory reduction (eps_+=eps_-=7/200000), continuous piecewise-linear Q_+/Q_-, decoupled marked-boundary profile H(0+) > W(1/(2B)) (Delta_H=3.025e-5, H'<=0.00829<1/64), closed-form sigma-asymmetric concavity, and two-region chord allowance at n=49152. Verified by dual zero-shared-code zero-float Python Fraction verifiers (verify.py + blind verify_independent.py, 12/12 negative controls rejected, witness_sha256 5759f1453123bee3ad97d8fb853ca32e5cff41d6d4b552c27006222d0c277448), 6/6 active zero-Mathlib Lean 4.35.0 kernels (lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, Rust nanoda_bin checking 1,875 decls strictly under [propext, Quot.sound] with ZERO Classical.choice, 12/12 core numerical theorems using [] axioms, plus live sorry tamper test), and GREEN Ubuntu GitHub Actions CI (https://github.com/0thernes/erdos-142-behrend-4c-signed-asymmetric/actions/runs/49624849051). Software Heritage SWHID swh:1:snp:df0ad496d736fbcbbec2745a2f01276cf2e5e578. Zenodo DOI 10.5281/zenodo.25266985 (concept 10.5281/zenodo.25266984) (ORCID auto-synced). Erdos Problem #142 remains open.

## Verification Boundary (Honest Epistemic Scope)

Standalone public zero-Mathlib Lean 4.35.0 repository archived with frozen 8-page AMS-LaTeX PDF, 6-kernel audit receipt, dual zero-float Python Fraction verification receipt, SHA-256 manifest, and pinned commit SHA. Continuous Lebesgue/Fubini and Green-Wolf transfers remain prose-checked in the manuscript as in [Gu2026]/[Kaw2026b]. Preprint (not peer reviewed); AI assistance transparently disclosed; Erdos Problem #142 remains open. Live Zenodo DOIs: archival software release 10.5281/zenodo.25266985 (Concept 10.5281/zenodo.25266984) and companion Preprint DOI 10.5281/zenodo.25269364 (Concept 10.5281/zenodo.25269363), linked to ORCID 0009-0006-8168-9648; Software Heritage snapshot swh:1:snp:df0ad496d736fbcbbec2745a2f01276cf2e5e578; submitted to teorth/optimizationproblems PR #932 (superseding #928).
