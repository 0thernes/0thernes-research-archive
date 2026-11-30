# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Dual-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v1.4.0` (2026-11-30)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `d165126239db9e3e63bb343be2b373d572e97172` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v1.4.0 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `b741d1fc58878eaac90a17e437b67ab2b6454be7a85f7b9f96b8c4e14e950e33` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/46473445004 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2710067/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Waves 1-6 & Tsotchke 27-Repo Bridge: complete exact k=4 world-record ladder beta_4(1..21) (+13 past Raff-Zeilberger 2009 D<=8) uncovering TWO hidden high-period k=4 Roth escapes (beta_4(11)=27/56 period 56 first_ap=12; beta_4(12)=beta_4(13)=33/70 period 140 first_ap=14, beating 8/17 by 1/1190) plus strict drop 11/27 <= beta_4(22) <= 7/16 < 5/11 (3,740,928 verified edges); certified strict drop beyond Astra D=51 plateau 14/65 <= beta_3(52) <= 11/48 < 3/13 (16,132,384 verified inequalities, 48 f_52(n) <= 11n + 317); dual-certified beta_3(19..26)=8/27 (V=14,273,328), beta_5(6)=11/17, I_3(1..52), and |V(k,D)|=I_k((k-1)D); pure-linear Round-2 Sherali-Adams half-barrier break without PSD at exact onset N=17 (<=0.487431, tightening to <=0.480612 at N=19) completing the 5-tier relaxation separation on H_3(N); double-implementation OpenMP verification of recurring log-concavity failure at N=63..65 and gap-closure N=67..69 completing (with Astra N=70..75) the gap-free N=1..75 map ({58,59}, {63,64,65}, {74}); 5-independent-kernel/6-run Lean 4.35.0 certification of all 40 Neon4Erdos142 theorems (including Class (E) Csajbok-Nagy Theta(sqrt N) formalization, k=4 saturation sandwich [ceil(sqrt N), N^{log_5 3}], SoS_2/SA_2^full barriers, Erdos142Patched refutation, and 12 Wave 4 deformed-variant theorems); plus live compiled 1D/2D tsotchke/eshkol exact AD, native C11 libquantumsim.dll (N=4..14) + QGTL/MBL GOE quantum chaos, and pure-C SpinNN RBM exact crystal recovery (N=14..41).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 40/40 audited theorems certified across 5 independent Lean kernels in 6 runs: lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, nanoda_bin; 29/40 zero Classical.choice [12/12 Wave 4]; NegativeTamperTest exit 1)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 40 Lean 4.35.0 theorems are certified across 5 independent Lean kernels in 6 runs (0 sorry, 0 custom axioms, 29/40 zero Classical.choice, NegativeTamperTest exit 1); all bounded-difference beta_k(D) ladders, pure-linear SA_R2 dual certificates, double-implementation log-concavity counts, I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 records, and Kronecker Behrend counts are zero-float deterministic integer/rational certificates; float64 Lee-Yang roots, DFT/Gowers norms, ED/QGTL/MBL/libquantumsim.dll, SpinNN RBM training, Eshkol float64 AD, and R^2 fits are explicitly tagged numerical_approximation. Prior art audited against Raff-Zeilberger 2009, Csajbok-Nagy 2024/2025, Dash 2001, DEGS 1977, and OEIS A003002/A051013/A262347/A304884/A334187. Not peer reviewed; AI-assisted (Gemini 4 Neon) under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 lab/verify_all_probes.py && python3 lab/verify_sa_round2_certs.py --require-below-half && sha256sum -c CHECKSUMS.sha256
```
