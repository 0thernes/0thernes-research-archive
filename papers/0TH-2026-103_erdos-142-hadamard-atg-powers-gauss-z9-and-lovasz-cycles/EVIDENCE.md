# Evidence & Falsification Dossier — `0TH-2026-103`

**Title:** Hadamard-ATG Rigidity, All-Powers Additive Energy, Cyclotomic Gauss Bias-Rank, All-Prime (Z/p^2 Z)^n Slice Rank, and Lovasz Odd-Cycle Sandwiches in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles |
| Pinned Git Submodule | `repos/erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles` @ `ab433ab5b6b31b8788f5aecf080b97fa429128bc` |
| GitHub Release | https://github.com/0thernes/erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-103_erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles/Donahue_2026_erdos142_hadamard_atg_powers_gauss_z9_and_lovasz_cycles.pdf` |
| Frozen PDF SHA-256 | `53e6e934e8f765f5aa977adfb71780947c14f3d7b77fa7e378b1234ce530c8a8` |
| arXiv / Source Bundle SHA-256 | `c136d9b34a444262280a8ef45511c2844be49ca6cbb2f76e163d980beb2f54a8` |
| CI Verification Run | https://github.com/0thernes/erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles/actions/runs/51447931604 |
| Software Heritage SWHID | `swh:1:snp:1cf36732f262992063b633286a57a6e900b043b5` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar sovereign suite (9 Lean files, 12,109 lines, 327 public theorems, 80/80 audited declarations strictly within [propext, Classical.choice, Quot.sound], 13 constructive non-vacuity and adversarial negative controls, Ubuntu CI #51447931604 SUCCESS, DigiCert RFC 3161 TSA 719b60d1, SWH swh:1:snp:1cf36732, 8-page 0-warning 0.00-pt AMS-LaTeX monograph) uniting five zero-overlap pillars surrounding Erdos Problem #142 (R351-R355): (1) constructive all-s Hadamard determinant (det A)^2 <= prod ||A_i||^2 and Frobenius-AM-GM s^s (det A)^2 <= (||A||_F^2)^s over QRat, all-d Tao diagonal slice rank, all-d >= 2 Coppersmith-Winograd slice-rank <= 3 vs full-rank 3-cut (det = 1) separation, and Z[sqrt(2)] trace two-error split; (2) constructive all-t >= 1 effective Wigert-Ramanujan tau(n)^t <= ((2t)^t)^(2^t) n, unconditional zero-abc all-d >= 2 powers additive energy (E(S) - |S|^2)^t <= ((2t)^t)^(2^t) M^d |S|^(2t), Cauchy-Schwarz energy-sumset, congruum, and Rudin bridge; (3) exact all-odd-prime cyclotomic Z[zeta_p] Gauss-sum analytic-rank law galoisEnergy(S_M) = (p-1) p^n |ker(M+M^T)|, cubic Hessian bias-kernel bound, Renyi-2 subspace conditioning, linear-vs-quadratic codimension collapse, and explicitly tagged REDUCTION_ONLY M03 quadratic-spreadness bridge with non-vacuity and necessity controls; (4) all-prime Fermat-quotient carry polynomial identity, constructive RREF Tao slice rank over F_p, unconditional all-odd-prime Petrov-Pohoata/Speyer bound |A| <= 3 N_{p^2}(n) on (Z/p^2 Z)^n, explicit rational all-n Chernoff crowns strictly beating Ellenberg-Gijswijt coset unions (7.847^n on (Z/9Z)^n, 21.33^n on (Z/25Z)^n, 41.53^n on (Z/49Z)^n, and universal (Z/(9t)Z)^n lift), plus 4 pure-kernel 1D extremals (4, 4, 5, 6); (5) eigenvalue-free SOS-kernel Lovasz Kronecker-telescoping engine over QRat and QS5 = Q(sqrt(5)), first zero-Mathlib Lean 4 proof of Lovasz (1979) exact Theta(C_5) = sqrt(5) (alpha(C_5^d)^2 <= 5^d all d, alpha(C_5^(2m)) >= 5^m all m), universal balanced-binary theorem alpha(C_n^D) >= n^(D-1) (all D >= 1, n >= 2^D), and sparse cyclic-Cholesky all-d Lovasz upper bounds paired with pure-kernel sharp lower bounds sandwiching all five open low odd cycles C_7 (343^(1/5) .. 385/116), C_9 (81^(1/3) .. 423/97), C_11 (148^(1/3) .. 264/49), C_13 (247^(1/3) .. 442/69), and C_15 (381^(1/3) .. 675/91).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 9 Lean files, 12,109 lines, 327 public theorems, 80/80 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 9 zero-axiom and 2 choice-free declarations, Ubuntu CI #51447931604 SUCCESS passing lake build + leanchecker --fresh Wave7Crowns + 80/80 VerifyAxioms diff + AST zero-float zero-ast.Div Python oracle & 5/5 negative tamper tests + check_readme_axioms.py + 28/28 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave7Crowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 9 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 80/80 declarations strictly within [propext, Classical.choice, Quot.sound] (9 zero-axiom, 2 choice-free); Ubuntu CI #51447931604 passes lake build, leanchecker --fresh Wave7Crowns, 80/80 VerifyAxioms diff, AST zero-float zero-ast.Div Python oracle + 5/5 negative tamper tests, check_readme_axioms.py, and 28/28 sha256sum -c CHECKSUMS.sha256; live negative Lean tamper test verified locally; DigiCert RFC 3161 TSA 719b60d1 and permanent Software Heritage snapshot swh:1:snp:1cf36732f262992063b633286a57a6e900b043b5 (doi: null, no external DOI minted). Scope boundaries: m03_quadratic_spreadness_4ap_reduction_ONLY is explicitly REDUCTION_ONLY; Erdos Problem #142 (,000), Rudin square-AP conjecture, quantitative quasipolynomial r_4(N), polynomial U^4(Z) inverse theorems, exact (Z/p^2 Z)^n cap-set bases, and exact Shannon capacities Theta(C_n) for odd n >= 7 remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles && sha256sum -c CHECKSUMS.sha256 && lake build && lake env leanchecker --fresh Wave7Crowns && lake env lean VerifyAxioms.lean | diff -u verify_axioms_output.txt - && python3 scripts/verify_wave7.py && python3 scripts/check_readme_axioms.py
```
