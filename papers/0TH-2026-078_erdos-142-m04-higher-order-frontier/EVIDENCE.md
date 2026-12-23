# Evidence & Falsification Dossier — `0TH-2026-078`

**Title:** Higher-Order Szemeredi Obstructions, Step-3 Nilpotent Geometry, Order-4 Rank Separation, and Universal Gap-Slack Bounds for Erdos Problem #142 (Target M04)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-m04-higher-order-frontier |
| Pinned Git Submodule | `repos/erdos-142-m04-higher-order-frontier` @ `37f8afa70ebc0f93fa1d171680aac8aa4e2433ce` |
| GitHub Release | https://github.com/0thernes/erdos-142-m04-higher-order-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-078_erdos-142-m04-higher-order-frontier/Donahue_2026_erdos142_m04_higher_order_frontier.pdf` |
| Frozen PDF SHA-256 | `fac1f07fd9842f098b6f994542dc6f58495f2d4427d25e722abba7aadbdd2900` |
| arXiv / Source Bundle SHA-256 | `bbf62dcf7822a0dedc99310a677fd4d2785231531c06fa07c81f39d90f1692e8` |
| CI Verification Run | https://github.com/0thernes/erdos-142-m04-higher-order-frontier/actions/runs/51217047730 |
| Software Heritage SWHID | `swh:1:rev:37f8afa70ebc0f93fa1d171680aac8aa4e2433ce` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Sovereign 7-module zero-Mathlib Lean 4.36.0 Target M04 suite (7,235 lines, 367 declarations, 221 public theorems, 38/38 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0, AST-audited zero-float Python oracle + live sorry tamper rejection + M04 Adversarial Arena, 0-warning 8-page AMS-LaTeX monograph) establishing: (1) Exact 3-step nilpotency & step-2 separation of U_4(Z), exact integer-cleared step-3 BCH identity (scale 279936), unconditional all-s commutator filtration & s-step nilpotency of U_{s+1}(Z) (all s>=1), Leng (2024) safe-interior cubic bracket Delta^3/Delta^4=0, and Bourgain regular nil-Bohr radius existence; (2) Unconditional all-order strict Gowers separation on F_2^d (all d>=1), pure-kernel 4-level quartic separation on F_2^4 (U^2<U^3<U^4<U^5=1), and exact constant-1 U^3 and M04 U^4 bilinear phase-graph additive energy; (3) First zero-Mathlib unbounded order-4 separation prank_4(T_n)=1 < n=srank_4(T_n) for ALL primes p and ALL n>=1, strict order-d diagonal bias, and 16-term quartic polarization; (4) Conditioned single-atom cubic-quadratic variety elimination (R_3+1 eqs) severing the 3^{d_3} cascade (Trap 5: 12 vs 324, 27x at d_3=4) + zero-float fiber pigeonhole; (5) Constructive Combinatorial Nullstellensatz proofs of Alon-Furedi hyperplane covering, Jamison-Brouwer-Schrijver blocking sets (|B|>=n(p-1)+1), exact all-prime r_p(F_p^2)=(p-1)^2, r_p(F_p^n)<=p^{n-2}(p-1)^2, and exact caps r_5(F_5^2)=16, r_7(F_7^2)=36; (6) 5-tier M04 strict rate-ladder tower (Gowers<LSS<Polylog<SuperPoly<Quasipoly), Rankin q>=3 feasibility ceiling for k=5, and REDUCTION_ONLY 3-Killer quasipolynomial closure with explicit non-vacuity and 3 adversarial necessity counterexamples; (7) Universal all-k Gap-Slack Residue Pigeonhole threshold 10e^2+11e+9<=3k => r_k(k^2)<=k^2-k-(e+1) (Omega(sqrt k) saving), pure-kernel k=4..9 DFS certification (1,112 nodes, 0 native_decide), complete all-k>=4 two-scale lift r_k(N)<=N-floor(N/k)-(e+1)floor(N/k^2), and prime square-block sandwich (p-1)^2<=r_p(p^2)<=p^2-p-2.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 7 core modules, 7,235 lines, 367 declarations / 221 public theorems, 38/38 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across M04Frontier & Solution)
- **Library Entry Point:** `M04Frontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 7 M04Frontier modules + Solution.lean compile in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit=false, warningAsError=true, pass VerifyAxioms.lean (38/38 strictly in [propext, Classical.choice, Quot.sound]) and independent Ubuntu leanchecker --fresh (CI #51217047730), and are cross-checked by zero-float AST-audited Python oracles. The 3-Killer quasipolynomial closure in Module 6 is strictly tagged REDUCTION_ONLY; Killers A, B, and C are not proved unconditionally over Z or F_7^n. Module 7 Gap-Slack bounds are exact non-asymptotic finite-block / two-scale bounds (O(1/k) density saving) and are not claimed as o(N) Szemeredi improvements. Erdos Problem #142 ($10K), integer r_4(N) past Green-Tao (2017), and integer r_k(N) (k>=5) past Leng-Sah-Sawhney (2024) remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-m04-higher-order-frontier && sha256sum --strict -c CHECKSUMS.sha256 && python3 scripts/verify_m04_frontier.py && python3 scripts/m04_adversarial_arena.py
```
