# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Dual-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v1.8.0` (2026-12-02)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `63018b97170d00378f5929b73cbe243b7170efbd` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v1.8.0 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `cdf3e7032c79860b5e11bb991d6af62ffa551f421924806c200967453f4b2a3d` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/46974617271 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2718792/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Waves 1-11 & Tsotchke 27-Repo Bridge: 123/123 zero-Mathlib Lean 4.35.0 theorems across 23 modules (50/123 zero Classical.choice, 0 forbidden axioms, lake build --wfail + leanchecker exit 0) closing alpha_4(H_5)=m_3(AG(3,5))=42 (HeisenbergH5.lean, Q13), universal exponent-4 abelian bound 2|S|<=|G|+|G[2]| closing alpha_4(Z_4^3)=36 in zero search (Exponent4GroupBound.lean), infinite-dimensional sharp Z_4^n dichotomy with equality iff n in {1,2,3} and strict drop for all n>=4 (Z4RankObstruction.lean: alpha_4(Z_4^4)<=135), order-64 abelian staircase & Z_2-doubling (Order64Abelian.lean), universal extraspecial 2-group half-density escape & order-16 non-abelian k=3/k=4 sign-flip (Extraspecial3APEscape.lean), general k-AP Erdos-Selfridge potential theorem strictly in [propext, Quot.sound] (ErdosSelfridgeKAP.lean), T5.17/E21 saturation asymptotics (SaturationAsymptotics.lean), kernel-checked DIMACS+RUP+deletion LRAT soundness with 6 live CaDiCaL replays & zero-TCB W(2;3)<=9 (LratSoundness.lean), P5.7 RothEscape + cap_3(Z_13..Z_19) + higher-k escapes (RothEscape.lean), T5.11 exact PSD onset N=15 & T5.10 dual (PsdSeparation.lean), INF1 totalizer soundness, Csajbok-Nagy Theta(sqrt N) formalization, k=4 saturation sandwich, SoS_2/SA_2^full barriers, Erdos142Patched refutation, and 12 Wave 4 deformed-variant theorems; 110/110 6-family Verified-LRAT SAT suite + 6/6 SB38 tamper controls; dual-certified Rust/C++/Zig bounded-difference ladders; pure-linear SA_R2 half-barrier break (< 0.480613); Zig 0.17.1 double-verified gap-free N=1..100 top-tail log-concavity + 4th failure at N=104 (ratio 0.937430); compiled Eshkol AD, native 16-qubit libquantumsim.dll + QGTL/MBL + quantum_rng.o RCT (120-site Z_4^4 witness), and pure-C SpinNN RBM.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 123/123 audited theorems across 23 modules, lake build --wfail + leanchecker exit 0, 50/123 zero Classical.choice, 0 forbidden axioms, NegativeTamperTest exit 1; Waves 1-8 67/67 and Waves 10-11 chained frontier modules additionally certified across 5 independent Lean kernels in 6 runs)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 123 Lean 4.35.0 theorems across 23 zero-Mathlib modules are verified by lake build --wfail and leanchecker (0 sorry, 0 native_decide, 0 custom axioms, 50/123 zero Classical.choice, NegativeTamperTest exit 1; Waves 1-8 67/67 and Waves 10-11 chained modules additionally certified across 5 independent Lean kernels); all 110 SAT UNSAT proofs are independently verified by pure-Python LRAT checking with 6/6 SB38 tamper rejections; all bounded-difference ladders, SA_R2 dual certificates (outward-rounded), gap-free N=1..100 + N=104 log-concavity counts, I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 records, G7 blindspots, 120-site Z_4^4 witness, and Kronecker Behrend counts are zero-float exact integer/rational certificates; float64 Lee-Yang roots, DFT/Gowers norms, ED/QGTL/MBL/libquantumsim.dll, SpinNN RBM training, Eshkol AD, and R^2 fits are tagged numerical_approximation. All Neon-lane errata including E34 and LratSoundness axiom prose closed. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 -B -m unittest discover -s sat -p "test_*.py" -v && python3 lab/verify_all_probes.py && python3 lab/verify_sa_round2_certs.py --require-below-half && sha256sum -c CHECKSUMS.sha256
```
