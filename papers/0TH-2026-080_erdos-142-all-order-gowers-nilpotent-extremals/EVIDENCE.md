# Evidence & Falsification Dossier — `0TH-2026-080`

**Title:** All-Order Gowers Separation, Exact UT_{s+1}(Z) Nilpotency, Zero-Complex Quadratic Equidistribution, and Pure-Kernel Extremals for the Erdos Problem #142 Battlespace  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-all-order-gowers-nilpotent-extremals |
| Pinned Git Submodule | `repos/erdos-142-all-order-gowers-nilpotent-extremals` @ `992ed610bdc942b7c2e06cc4fb84213482e84d8c` |
| GitHub Release | https://github.com/0thernes/erdos-142-all-order-gowers-nilpotent-extremals/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-080_erdos-142-all-order-gowers-nilpotent-extremals/Donahue_2026_erdos142_all_order_gowers_nilpotent_extremals.pdf` |
| Frozen PDF SHA-256 | `119a42e949093c342f27e38eb14b388b9690fa21bed9db86817210b414f859fe` |
| arXiv / Source Bundle SHA-256 | `5c61051cae563f2f84f32b7a1385b9f10c29b3e37b6fef013b6de4e8256af788` |
| CI Verification Run | https://github.com/0thernes/erdos-142-all-order-gowers-nilpotent-extremals/actions/runs/51217560803 |
| Software Heritage SWHID | `swh:1:rev:992ed610bdc942b7c2e06cc4fb84213482e84d8c` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Standalone zero-Mathlib Lean 4.36.0 library (AllOrderFrontier: 6 core modules, 10 Lean files, 6,710 lines, 229 theorems, 68/68 axiom-audited crowns strictly in [propext, Classical.choice, Quot.sound], Ubuntu leanchecker --fresh exit 0, AST-audited zero-float exact-integer Python 3 oracle 10/10 + live sorry-tamper rejection, and 0-warning 8-page AMS-LaTeX monograph) establishing: (1) Unconditional all-s >= 1 exact nilpotency class = s of integer unitriangular UT_{s+1}(Z) with explicit (s-1)-fold transvection witness E_{0,s} != I, plus carry-free bracket quadratics and carry-event telescoping; (2) Unconditional all-s >= 1 strict Gowers separation ||phi_s||_{U^s} < ||phi_s||_{U^{s+1}} = 1 on F_2^s via 2^{s+1} > 2^s pigeonhole linear dependence; (3) Discrete Bourgain regular Bohr radius, universal all-k no-wrap k-AP transfer at P >= 2N-1 contrasted sharply with Freiman k-sumset isomorphism threshold P >= k(N-1)+1, and all-odd-prime U^3 cocycle symmetry and exact quadratic integration; (4) Zero-complex exact-integer Green-Tao single- and multi-quadratic factor equidistribution, Kazhdan-Ziegler cubic-bias-to-derivative identity, linear-cost rank regularization (<= d_1 + 2 d_2 R), adversarial refutation of unit-density steps, and non-vacuous REDUCTION_ONLY M03 halting bridge; (5) All-dimension d >= 1 corner-to-(d+1)-AP lift, exact Freiman |A+A| = 2|A|-1 iff AP, well-founded PET induction termination, all-p >= 2 dM^2 Behrend curvature lock, Kelley-Meka log-loss law theta_3 = 1/(a+b), Portal I definability separation, and all-order Gowers dual pairing <f, D_s f> = U_s^{2^s}(f) + division-free integer Pythagorean orthogonal projection + Koopman-von Neumann halting OS; (6) Pure-kernel extremals (decide +kernel backed by proved-sound B&B): exact 2D corners c_2(Z/7Z) = 22 (22-pt witness + 5 affine reps + 11,940 nodes), 6 new Paley primes 269..317 (all 31 primes p=1 mod 4 <= 317), unconditional zero-Mathlib Fermat's Little Theorem proving r_cube(Z/pZ) = 1 for all p = 2 (mod 3) plus all 9 exact primes p = 1 (mod 3) <= 73, 8 non-abelian groups (D_12, Dic_3, D_14, D_16, Q_16, SD_16(6,3), M_16(8,4), and smallest odd-order non-abelian group F_21 = C_7 x| C_3 with (7,7)), 6 new D=8 odd-cycle Shannon records C_31..C_45 (Theta(C_41)>=20.3613904960, Theta(C_45)>=22.3569036480), and exact progression saturation s_3(13..16)=4, sharp jump s_3(17)=5, s_4(13..15)=7.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 10 .lean files, 6,710 lines, 229 theorems, 68/68 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh AllOrderFrontier & Solution exit 0)
- **Library Entry Point:** `VerifyAxioms.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 Lean files (229 theorems, 68 audited crown declarations) compile in standalone zero-Mathlib Lean 4.36.0 (autoImplicit = false, warningAsError = true, zero sorry/admit/native_decide), pass VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] and independent Ubuntu leanchecker --fresh AllOrderFrontier & Solution (CI #51217560803), and are cross-checked by an AST-audited zero-float Python 3 oracle with live sorry tamper rejection. Conditional halting reductions (m03_multiplicative_halting_reduction) are explicitly tagged REDUCTION_ONLY. Erdos Problem #142 ($10K), unconditional asymptotic upper bounds for integer r_3(N)/r_4(N)/r_k(N), Rankin asymptotic exponent 1/ceil(log_2 k), and asymptotic Singularities S1-S5 remain strictly OPEN worldwide. Not externally peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-all-order-gowers-nilpotent-extremals && sha256sum --strict -c CHECKSUMS.sha256 && python3 -I -B scripts/verify_all_order.py --with-lean
```
