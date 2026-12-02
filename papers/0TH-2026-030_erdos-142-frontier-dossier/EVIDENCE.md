# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Dual-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v1.5.1` (2026-12-02)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `0bb1e6218cb63a66aa4ce91c8a6602aee2e530a4` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v1.5.1 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `bd299d762d7d3113bae3ebb5633312318463ee21e999593ebd19e0c2f70778f1` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/46848623975 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2715747/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Waves 1-8 & Tsotchke 27-Repo Bridge: 67/67 zero-Mathlib Lean 4.35.0 theorems (40/67 zero Classical.choice, 5-independent-kernel/6-run certified) closing T5.11 (exact PSD onset N=15: G(N) < 4N/7 for all N >= 15, 25/3 <= G(15) <= 433/51), T5.10 dual (SA_{R1}(7m) <= 4m), INF1 totalizer SAT soundness, higher-cutoff & Szekeres r_3(122) >= 32 witnesses, Class (E) Csajbok-Nagy Theta(sqrt N) formalization, k=4 saturation sandwich [ceil(sqrt N), N^{log_5 3}], SoS_2/SA_2^full barriers, Erdos142Patched refutation, and 12 Wave 4 deformed-variant theorems; 6-family Verified-LRAT SAT proof suite (78/78 CaDiCaL 2.1.2 UNSAT proofs + exact SAT witnesses verified by zero-dependency pure-Python lrat_checker.py plus 6/6 SB38 negative-control tamper rejections); exact k=3..6 bounded-difference ladders extending Raff-Zeilberger 2009: beta_3(19..26)=8/27, 14/65 <= beta_3(52) <= 11/48 < 3/13 (16,132,384 verified edges), exact beta_4(1..21) uncovering two hidden k=4 Roth escapes (27/56 period 56, 33/70 period 140), exact beta_5(7..24)=16/25 & 5/9 <= beta_5(25) <= 5/8, exact beta_6(5)=11/15 (hidden period-30 Roth escape 22/30, first_ap=6), exact beta_6(6)=5/7, 2/3 <= beta_6(7) <= 13/19, 2/3 <= beta_6(8) <= 17/25; pure-linear SA_R2 half-barrier break (< 0.480613 at N=19); gap-free double-verified exact top-tail log-concavity N=1..96 (failures exclusively at {58,59}, {63,64,65}, {74}; crediting OEIS A334187 for n<=70); G7 swap-graph/5-smooth/reversal/near-AP blindspots; compiled 1D/2D tsotchke/eshkol AD, native libquantumsim.dll + QGTL/MBL GOE chaos, and pure-C SpinNN RBM.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 67/67 audited theorems certified across 5 independent Lean kernels in 6 runs: lean, leanchecker, leanchecker-paranoid, con-leche [3,820 decls], con-ron [3,820 decls], nanoda_bin [4,167 decls]; 40/67 zero Classical.choice; NegativeTamperTest exit 1)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 67 Lean 4.35.0 theorems are certified across 5 independent Lean kernels in 6 runs (0 sorry, 0 custom axioms, 40/67 zero Classical.choice, NegativeTamperTest exit 1); all 78 SAT UNSAT proofs are independently verified by pure-Python LRAT checking with 6/6 SB38 tamper rejections; all bounded-difference ladders, SA_R2 dual certificates (outward-rounded), gap-free N=1..96 log-concavity counts, I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 records, G7 blindspots, and Kronecker Behrend counts are zero-float exact integer/rational certificates; float64 Lee-Yang roots, DFT/Gowers norms, ED/QGTL/MBL/libquantumsim.dll, SpinNN RBM training, Eshkol AD, and R^2 fits are tagged numerical_approximation. All Neon-lane errata (LA-N1..LA-N5, E21, E28, E29/OI32, E32/OI30, GR123) closed in v1.5.0. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 -B -m unittest discover -s sat -p "test_*.py" -v && python3 lab/verify_all_probes.py && python3 lab/verify_sa_round2_certs.py --require-below-half && sha256sum -c CHECKSUMS.sha256
```
