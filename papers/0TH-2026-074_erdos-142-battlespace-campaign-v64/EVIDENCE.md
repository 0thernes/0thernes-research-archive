# Evidence & Falsification Dossier — `0TH-2026-074`

**Title:** Erdos Problem #142 Battlespace Campaign v64.0: 288,312-Word Pure-Kernel Zero-Mathlib Lean 4.36.0 Higher-k Rankin Suite (5 New Fleet Tier-6 Stage-2 Densities, 11 New All-Time Tier-6 Constants, and First Pure-Kernel m=27 Stage-4 Howell Lift)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v64 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v64` @ `35bf7c3d007bbf69aa6ac61af8e26297135f3033` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v64/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-074_erdos-142-battlespace-campaign-v64/main.pdf` |
| Frozen PDF SHA-256 | `ca4bb7595d13804956815d550e746f22cac3f41ea38c020ba7bcb6fc931b980f` |
| arXiv / Source Bundle SHA-256 | `08c29115fe6b9ef3ea71f090e946da0fbecdb6649a4f89d22ee0b9f3d46fa064` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v64/actions/runs/51183626721 |
| Software Heritage SWHID | `swh:1:rev:35bf7c3d007bbf69aa6ac61af8e26297135f3033` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Standalone 27-module zero-Mathlib Lean 4.36.0 suite exhaustively certifying 288,312 modular and Howell-normal-form words across Stages 2, 3, 4, and 5 of the higher-k Rankin program (34/34 crown declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu leanchecker --fresh CampaignV64 exit 0 in 23m44s, AST-audited zero-float zero-ast.Div Python verifier with 8 negative controls, 0-warning 5-page AMS-LaTeX monograph): (1) All 5 strict all-time fleet Tier-6 Stage-2 densities rho_2 at k=44,48,52,56,62 (2823/4900, 101/175, 56719/98000, 281957/486332, 6949/11700; 57,948 words) plus all 6 Stage-5 Phi_2 Delta^17 Howell lifts over Z/3Z (39,366 words), setting 11 new all-time Tier-6 constants C_44..C_51 and C_62..C_64 (C_44<17.512811..C_64<14.371653) and beating Lewis, v60, and v62 across all 21 lengths k=44..64; (2) First-ever 100% pure-kernel m=27 Stage-4 Howell lift (k=26 S4_M27, rho_8=13513/1093500>1/81, all 4 Howell axioms over Z/27Z, 55 minimal duals, 270-bit GMP LUT sShift26Packed, 177,147 words) plus all 8 Stage-3 D4_M3 lifts (11,664 words), 12 monotone mixed-(u_2+u_3) duals (U_max=2/125), and k=27 octic lift (2,187 seed pairs); (3) Independent 7-parameter k=8 symmetric quadratic lift (+64.86 OOM over Lewis, C_0-C_8 > 7.285581e-49; crediting Campaign v63 as overall #1 at k=8 +75 OOM and k=26..31).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, zero maxHeartbeats overrides, 27 modules / 28 .lean files, 212 theorems, 34/34 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh CampaignV64 exit 0)
- **Library Entry Point:** `CampaignV64.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 27 modules (212 theorems, 34 crown declarations) compile in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, zero maxHeartbeats overrides, pass diff-checked VerifyAxioms.lean and independent Ubuntu leanchecker --fresh CampaignV64 (CI #51183626721), and are cross-checked by scripts/verify_v64.py. Continuum Rankin transfer follows Zachary J. Lewis (2026); Lewis retains k=9..13, Campaign v63 leads k=8 and k=26..31, Campaign v62 leads combined Stage-2+3 k=14,17..21, and Campaign v61 holds marginally sharper Python-checked Stage-5 rho_16 at k=52..61. Erdos Problem #142 remains strictly OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v64 && sha256sum --strict -c CHECKSUMS.sha256 && python3 -I -B scripts/verify_v64.py && lake build CampaignV64 VerifyAxioms && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh CampaignV64
```
