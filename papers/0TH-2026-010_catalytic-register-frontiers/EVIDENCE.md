# Evidence & Falsification Dossier — `0TH-2026-010`

**Title:** Positive-Characteristic Dichotomy and Improved Three-Register Exponents in Passive Catalytic Register Programs (the frozen PDF title says 'Optimal'; optimality is not proved)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Computational Complexity / Algebraic Complexity / Formal Verification  
**Version / Date:** `v1.0.1` (2026-11-24)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; LIVE Palomar Registry high-trust PALOMAR-2026-11-26-000004 & Zenodo DOI 10.5281/zenodo.24517198)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/catalytic-register-frontiers |
| Pinned Git Submodule | `repos/catalytic-register-frontiers` @ `4bfeabb05a960450114f975f477259ccf189cdf1` |
| GitHub Release | https://github.com/0thernes/catalytic-register-frontiers/releases/tag/v1.0.1 |
| Frozen Archived PDF | `papers/0TH-2026-010_catalytic-register-frontiers/Donahue_2026_catalytic_register_frontiers.pdf` |
| Frozen PDF SHA-256 | `ec4b07e420732f83e8dabc3370f8b19516934a71df371e7fda3e59b76ceeabc9` |
| arXiv / Source Bundle SHA-256 | `02f75d98665c48386caf0f8005d822dc31f1dbcbbbee79f43225beda2f857b93` |
| CI Verification Run | https://github.com/0thernes/catalytic-register-frontiers/actions/runs/45504696131 |
| Software Heritage SWHID | `swh:1:snp:f960eeda6f145e54c0ac52538ace866a16e24085` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24517198 |
| Palomar Registry | [`PALOMAR-2026-11-26-000004`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000004&version=2) |

## Core Result

Extends Vinciguerra (arXiv:2609.18692) with new machine-checked results; no question posed in that paper is resolved: (1) proves, under formal-polynomial cleanliness with program constants in F_p, a base-p digit-sum characterisation of two-register passive catalytic programs over every prime field F_p (f in RP^{pass}_{F_p}(2,t) iff s_p(d) <= min(p-1, t-1) for all d >= 2 with alpha_d != 0), showing the characteristic-0 lower bounds do not extend to characteristic p (x^{p^m} in 2 accesses) and that no such program yields the formal polynomial x^d when s_p(d) >= p (e.g., x^3 with F_2 constants; as a function on F_2, x^3 = x), plus sharp F_4 separation (t_min(5)=3, t_min(3)=4, x^7 impossible) and literal commutative-ring/F_4-algebra soundness bridges; (2) proves strictly bilinear 2-access Frobenius collapse x^{2^k} over any char-2 commutative ring in k+1 registers (4k-2 ops, and k+2 registers with strictly distinct operands); (3) improves the 4-register powering exponent bound from log_5 4 ~ 0.861353 to log_13 8 ~ 0.810714 via explicit 3-register programs for x^7..x^15 with t = 5..9 input accesses (t = 8 minimises log_{2t-3} t over integers t >= 4; no upper bound for 3-register programs is proved, so optimality is open), formalizing 4-register passive powering for all N >= 1 over rings where D_8, 12! and (floor(log_13 N)+1)! are invertible (T3h) and algebraic product-ring streaming frequency moments F_D (T3i) in Lean 4.35, while a paper-level (not machine-checked) lift of prog5_x7 gives non-commutative matrix powering in O(N^{log_7 5}) recursive calls; and (4) proves a balanced zero-workspace bilinear multilinear product x_0...x_{d-1} in log_2 d + 2 registers and (7d^2-4)/3 ops. Accompanied by 8/8 strict monotonic-ID verified CaDiCaL 2.1.2 LRAT UNSAT certificates (18,932 steps) contrasting Boolean XAG rigidity, 22/22 pytest suites, 100.0% Build Standard v1.1.0 compliance (62/62), live GitHub Pages SVG Blueprint, DigiCert RFC 3161 TSA, OpenTimestamps, and Sigstore SLSA attestations.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 14 module files, 8,069 lines, 20 exported theorems + prove_all + concrete 0 != 1 NonVacuity = 22 audited declarations; verified across lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, nanoda_bin, and Ubuntu CI lake check --paranoid incl. lean4lean 59,800 decls; Sigstore Rekor logIndex 4087684280 & Release Rekor 4087690760)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/Catalytic/NonVacuity.lean`

## Verification Boundary (Honest Epistemic Scope)

All 20 headline theorems, corollaries (including complete 4-register powering T3h and algebraic product-ring streaming pass bound T3i), literal commutative-ring soundness bridges (T1s, T1es), and concrete 0 != 1 non-vacuity witnesses (ModP 2/5/7/11/13, Fin 3 -> ModP 13, GF4, Int) are 100% machine-checked in zero-Mathlib Lean 4.35.0 across 14 module files (8,069 lines, 0 warnings, 0 forbidden tokens, strictly standard axioms) and verified on Ubuntu CI run 45504696131 (head = pinned commit) via lake check --paranoid (lean4lean 59,800 decls, nanoda, con-leche 59,803, con-ron 59,803, leanchecker-paranoid, lean) + Windows CI; exact arithmetic, Corollary 5.4 non-commutative matrix lifts, and 8/8 LRAT UNSAT certificates are verified in Tier-2 Python/CaDiCaL; streaming bit-space accounting (Cor. 5.3) and general non-commutative matrix lifting (Cor. 5.4) remain Tier-3 paper reductions; uniform D_{3,Q}^{pass}(t) = 2t - 3, r >= 4 loops, general F_{p^e} closed form, and Boyar-Find remain Tier-4 open problems. Not peer reviewed; the Zenodo DOI 10.5281/zenodo.24517198 is a self-deposit.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/catalytic-register-frontiers && bash scripts/run_all.sh all
```
