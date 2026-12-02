# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Dual-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v1.6.0` (2026-12-02)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `34ea060c34ed6ba8ff284223d4d1eec72bbfbc8d` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v1.6.0 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `8f56cafc988f7af0fd9f9221aa3d61700c1639425b66f18269bc3eb18e7cb9a4` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/46932281776 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2717862/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Waves 1-9 & Tsotchke 27-Repo Bridge: 99/99 zero-Mathlib Lean 4.35.0 theorems (48/99 zero Classical.choice, leanchecker-verified) closing T5.17/E21 saturation asymptotics (SaturationAsymptotics.lean: sat3/sat4, s_3(N)^2 <= 4N), kernel-checked DIMACS+RUP+deletion LRAT soundness (LratSoundness.lean: 12 zero-Classical.choice thms, 6 live CaDiCaL replays, 4 kernel tamper rejections, end-to-end zero-TCB W(2;3) <= 9), P5.7 RothEscape (period-177 D=12 56/177 vs 6/19 margin 2/3363, cap_3(Z_13..Z_19) = 4,4,5,6, higher-k Roth escapes), T5.11 exact PSD onset N=15 (G(N) < 4N/7 for all N >= 15, 25/3 <= G(15) <= 433/51), T5.10 dual (SA_{R1}(7m) <= 4m), INF1 totalizer SAT soundness, Szekeres r_3(122) >= 32, Class (E) Csajbok-Nagy Theta(sqrt N), k=4 saturation sandwich, SoS_2/SA_2^full barriers, Erdos142Patched refutation, and 12 Wave 4 deformed-variant theorems; 6-family Verified-LRAT SAT proof suite expanded to 110/110 CaDiCaL 2.1.2 UNSAT proofs + exact SAT witnesses verified by pure-Python lrat_checker.py + 6/6 SB38 negative-control tamper rejections; exact k=3..6 bounded-difference ladders extending Raff-Zeilberger 2009; pure-linear SA_R2 half-barrier break (< 0.480613 at N=19); gap-free double-verified N=1..96 log-concavity; G7 blindspots; compiled 1D/2D tsotchke/eshkol AD, native libquantumsim.dll + QGTL/MBL GOE chaos, and pure-C SpinNN RBM.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 99/99 audited theorems across 17 modules, lake build --wfail + leanchecker exit 0, 48/99 zero Classical.choice, NegativeTamperTest exit 1; Waves 1-8 67/67 additionally certified across 5 independent Lean kernels in 6 runs)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 99 Lean 4.35.0 theorems across 17 zero-Mathlib modules are verified by lake build --wfail and leanchecker (0 sorry, 0 native_decide, 0 custom axioms, 48/99 zero Classical.choice, NegativeTamperTest exit 1; Waves 1-8 67/67 additionally certified across 5 independent Lean kernels); all 110 SAT UNSAT proofs are independently verified by pure-Python LRAT checking with 6/6 SB38 tamper rejections; all bounded-difference ladders, SA_R2 dual certificates (outward-rounded), gap-free N=1..96 log-concavity counts, I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 records, G7 blindspots, and Kronecker Behrend counts are zero-float exact integer/rational certificates; float64 Lee-Yang roots, DFT/Gowers norms, ED/QGTL/MBL/libquantumsim.dll, SpinNN RBM training, Eshkol AD, and R^2 fits are tagged numerical_approximation. All Neon-lane errata closed. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 -B -m unittest discover -s sat -p "test_*.py" -v && python3 lab/verify_all_probes.py && python3 lab/verify_sa_round2_certs.py --require-below-half && sha256sum -c CHECKSUMS.sha256
```
