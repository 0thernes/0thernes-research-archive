# Evidence & Falsification Dossier — `0TH-2026-069`

**Title:** Twenty-Three New Higher-k Rankin Constant World Records, All-Prime Furstenberg-Sarkozy and Paley Exact Bounds, and Zero-Mathlib Lean 4.36.0 Additive-Combinatorial Infrastructure (Campaign v59.0)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification / Extremal Combinatorics  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v59 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v59` @ `4b1d8867e3f98a4d8d13cd79548016b7eab0477e` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v59/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-069_erdos-142-battlespace-campaign-v59/main.pdf` |
| Frozen PDF SHA-256 | `b0e9f9f2d18d4a3895cb2c1a97eb968e75402bc5af0b4480fbede28be25cb807` |
| arXiv / Source Bundle SHA-256 | `c688a86625e906c05f8d393a17533a3ce4e2c11871f541509c0a2ab576d16bf1` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v59/actions/runs/51111307637 |
| Software Heritage SWHID | `swh:1:rev:4b1d8867e3f98a4d8d13cd79548016b7eab0477e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (7 modules, 9 Lean files, 5,798 lines, 148 public theorems, 42/42 audited crown declarations strictly in [propext, Classical.choice, Quot.sound] plus 1 zero-axiom sharp boundary parabola theorem, independent lake env leanchecker --fresh CampaignV59 exit 0, exact zero-float Python oracle, live negative sorry tamper rejection, and 6-page 0-warning AMS-LaTeX monograph) establishing: (1) 23 new higher-k Rankin lower-bound constant records beating ZachL111 across Tier 3 (k=7 sharp optimal A_7=1/15, C_7 < 3.879184 + zero-axiom boundary parabola; k=6 C_6 < 5.004353; k=5 C_5 < 5.014536), Tier 5 (9 records k=22..25, 28..32 incl. C_32 < 9.079611), and Tier 6 (11 records k=33..43 via 38 and 51 pure-kernel octic witnesses incl. sub-18.00 C_41 < 17.977546); (2) unconditional all-prime Furstenberg-Sarkozy |A|^2 <= p, all-prime Paley omega(P_p)*alpha(P_p) <= p, and universal pure-kernel exact r_sq(Z/pZ) = alpha(P_p) for all 10 primes p == 1 (mod 4) up to p = 89; (3) unconditional all-prime Cauchy-Davenport (Dyson e-transform), Freiman minimal doubling (|A+A| = 2|A| - 1 => AP), and Ruzsa triangle inequality on Z; (4) quantitative cyclic Varnavides k-AP supersaturation (forall k >= 2, forall p > M), Walsh-Hadamard Parseval, Bogolyubov-Ruzsa 4A subspace supersaturation, and Rudin-Chang 4th-moment spectrum bound on F_2^n; and (5) unconditional all-s Gowers monotonicity tower, exact U^2/U^3 Walsh inverse gateways, and 2D corners box-norm Cauchy-Schwarz control on F_2^n.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh verified)
- **Library Entry Point:** `CampaignV59.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 7 modules (148 public theorems; 42 crown declarations audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] with 0 sorry, 0 admit, 0 native_decide) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent lake env leanchecker --fresh CampaignV59 (exit 0), exact zero-float Python oracle verification (scripts/verify_v59.py), live negative sorry tamper rejection, and clean Ubuntu GitHub Actions CI run #51111307637. Rankin constant theorems credit Zachary J. Lewis (ZachL111) for upstream Stages 1,2,3,5,6, gamma, and remaining lengths (k=8..21, 26..27, 44..64); continuum sphere discretization follows the cited Rankin transfer. Erdos Problem #142 ($10K), Rankin's asymptotic 1/ceil(log_2 k) exponent, integer r_3(N)/r_4(N)/r_k(N), and asymptotic Singularities S1-S5 remain explicitly OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v59 && sha256sum --strict -c CHECKSUMS.sha256 && lake build CampaignV59 VerifyAxioms && lake env leanchecker --fresh CampaignV59 && python3 -I -B scripts/verify_v59.py
```
