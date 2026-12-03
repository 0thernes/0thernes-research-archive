# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Tri-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v2.0.1` (2026-12-02)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `66adfb995ea3ad2e24b7729d483c0e9f66f27a43` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v2.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `8560c1c5cda9691d75ca116a4ddbad6c0bf7443935aee6ff200257b37d1593db` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/47054997785 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2720547/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Waves 1-11 Unified Seal & Tsotchke 27-Repo Bridge: 132/132 zero-Mathlib Lean 4.35.0 theorems across 24 modules (51/132 zero Classical.choice, 0 forbidden axioms, lake build --wfail + leanchecker exit 0) adding self-contained unconditional higher-k Roth escape (K6RothEscape.lean: exact beta_6(1..6), all-period cyclic ceiling 5/7, exact margin 2/105 at k=6,D=5, plus k=6,D=7 period-50 step-8 escape 17/25), closing alpha_4(H_5)=m_3(AG(3,5))=42 (HeisenbergH5.lean, Q13), universal exponent-4 abelian bound 2|S|<=|G|+|G[2]| closing alpha_4(Z_4^3)=36 in zero search (Exponent4GroupBound.lean), infinite-dimensional sharp Z_4^n dichotomy with equality iff n in {1,2,3} and strict drop for all n>=4 (Z4RankObstruction.lean: alpha_4(Z_4^4)<=135), order-64 abelian staircase & Z_2-doubling (Order64Abelian.lean), universal extraspecial 2-group half-density escape & order-16 non-abelian k=3/k=4 sign-flip (Extraspecial3APEscape.lean), general k-AP Erdos-Selfridge potential theorem strictly in [propext, Quot.sound] (ErdosSelfridgeKAP.lean), T5.17/E21 saturation asymptotics (SaturationAsymptotics.lean), kernel-checked DIMACS+RUP+deletion LRAT soundness with 6 live CaDiCaL replays & zero-TCB W(2;3)<=9 (LratSoundness.lean), P5.7 RothEscape + cap_3(Z_13..Z_19) + higher-k escapes (RothEscape.lean), T5.11 exact PSD onset N=15 & T5.10 dual (PsdSeparation.lean), INF1 totalizer soundness, Csajbok-Nagy Theta(sqrt N) formalization, k=4 saturation sandwich, SoS_2/SA_2^full barriers, Erdos142Patched refutation, and 12 Wave 4 deformed-variant theorems; 110/110 6-family Verified-LRAT SAT suite + 6/6 SB38 tamper controls; tri-verified compressed binary D-flow certificates through D=84 & k=4,D=27..34 (verify_dflow_cert.rs live in CI); 14/14 zero-float SA_R2 certificates through N=40 (<= 94,340,413/200,000,000 = 0.471702065); bit-for-bit opposite-traversal Zig ReleaseSafe + OpenMP gap-free N=1..100 top-tail log-concavity + 4th failure at N=104 (ratio 0.937430); compiled Eshkol Elsholtz-Roth 2026 AD, native 16-qubit libquantumsim.dll (k=3..6 QGTL), pre-registered 480-trial Intel RDSEED + Moonlab vs. PRNG null study (NULL_HELD_NO_ENTROPY_ADVANTAGE), pure-C SpinNN RBM, and Tectonic-clean v2.0.1 AMS-LaTeX monograph with 19-entry bibliography, notation/complexity tables, companion atlas v0.18.0 exact Q6=6/13 & Lasserre-2/3 sync, 54/54 Build Standard v1.2.0 + Playbook v1.3 10-pass review, cross-platform Ubuntu+Windows CI (4/4 jobs green incl. ASan/UBSan & build provenance), and SWH snapshot swh:1:snp:b91fcb9a9dc548c111f30528434bc22fdd24bf7c.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 132/132 audited theorems across 24 modules, lake build --wfail + leanchecker exit 0, 51/132 zero Classical.choice, 0 forbidden axioms, NegativeTamperTest exit 1; Waves 1-8 67/67 and Waves 10-11 chained frontier modules additionally certified across 5 independent Lean kernels in 6 runs)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 132 Lean 4.35.0 theorems across 24 zero-Mathlib modules are verified by lake build --wfail and leanchecker (0 sorry, 0 native_decide, 0 custom axioms, 51/132 zero Classical.choice, NegativeTamperTest exit 1; Waves 1-8 67/67 and Waves 10-11 chained modules additionally certified across 5 independent Lean kernels); all 110 SAT UNSAT proofs are independently verified by pure-Python LRAT checking with 6/6 SB38 tamper rejections; all compressed binary D-flow certificates (D=52..84, k=4 D=27..34), 14/14 SA_R2 dual certificates (N=16..19 & N=26..40), gap-free N=1..100 + bit-for-bit double-verified N=104 log-concavity counts, I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 records, G7 blindspots, 120-site Z_4^4 witness, and Kronecker Behrend counts are zero-float exact integer/rational certificates; float64 Lee-Yang roots, DFT/Gowers norms, ED/QGTL/MBL/libquantumsim.dll, 480-trial RDSEED nonparametric RCT, SpinNN RBM training, Eshkol AD, and R^2 fits are tagged numerical_approximation. All Neon-lane errata including E34 and LratSoundness axiom prose closed. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 -B -m unittest discover -s sat -p "test_*.py" -v && python3 lab/verify_all_probes.py && python3 lab/verify_sa_round2_certs.py --require-below-half && sha256sum -c CHECKSUMS.sha256
```
