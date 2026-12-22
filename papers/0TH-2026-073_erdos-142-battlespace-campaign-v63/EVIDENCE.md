# Evidence & Falsification Dossier — `0TH-2026-073`

**Title:** Erdos Problem #142 Battlespace Campaign v63.0: Sharp k=8 Curvature Lift (+75 OOM), Pure-Kernel 22,528-Case Stage-2 Lift (6 New Tier-5 World Records k=26..31), First Exact Non-Abelian r_3(G) for S_3..A_4, Pure-Integer F_5^n Meshulam-Roth, Gowers U^2/U^3/U^4, Heisenberg H_3(Z), MB5, and Hypergraph LP Weak Duality in Zero-Mathlib Lean 4.36.0  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-22)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-battlespace-campaign-v63 |
| Pinned Git Submodule | `repos/erdos-142-battlespace-campaign-v63` @ `e717b0c9ce7f1e0270dfe059aad96e52bedf9343` |
| GitHub Release | https://github.com/0thernes/erdos-142-battlespace-campaign-v63/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-073_erdos-142-battlespace-campaign-v63/main.pdf` |
| Frozen PDF SHA-256 | `33f1687d9d0a1325e7d2e0c1aa4e9532335859b1962fd50991fd1588d45828c5` |
| arXiv / Source Bundle SHA-256 | `26a8d537a8ad9fe81ba61814a83d0c6b236a1922d21dda975bed343dfee18f38` |
| CI Verification Run | https://github.com/0thernes/erdos-142-battlespace-campaign-v63/actions/runs/51155851164 |
| Software Heritage SWHID | `swh:1:rev:e717b0c9ce7f1e0270dfe059aad96e52bedf9343` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 sovereign formalization (9 core modules + Palomar Challenge/Solution, 13 tracked Lean files, 5,262 lines, 308 declarations, 44/44 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], independent Ubuntu lake env leanchecker --fresh Solution exit 0, AST-audited zero-float Python oracle scripts/verify_v63.py --with-lean with 0 float literals / 0 float-math refs + live negative sorry tamper rejection, and 0-warning 6-page AMS-LaTeX monograph) establishing: (1) Sharpened k=8 quadratic curvature lift: exact 4-regime Lemma 4 (j=6, Type 3) linear curvature bound -(909/400)h (440,000x tighter than Lewis's -10^6 h) + all 10 exact rational Theorem 1 inequalities certifying C_0 - C_{v63} > 7.29e-38 (>7.3e75x over Zach Lewis 9.974e-114 and >4.8e11x over Campaign v60 1.5e-49); (2) Pure-kernel 22,528-case Stage-2 [0,4/7) m=8 lift (rho_2 = 1133/2240 > 1/2, all 44 periodic orbits [12 u_4 + 32 u_8] x 512 modular phase words refuted by 155 Delta^3-orthogonal pure-Nat duals depending ONLY on [propext], K_disj(2,(2,3,5))=26) setting 6 new Tier-5 world records k=26..31 strictly beating Zach Lewis and Campaigns v59-v62 by -0.025 to -0.032 each (C_26<9.610688, C_27<9.441923, C_28<9.457259, C_29,30<9.313907, C_31<9.253411), plus Behrend 4c < 2.5053318843243 and Tier-4/5/6 sweeps; (3) First pure-kernel exact (r_3^{prog}(G), r_3^{eq}(G)) for all 5 smallest non-abelian groups S_3(4,2), Q_8(4,2), D_8(4,2), D_10(4,3), A_4(8,5) plus unconditional finite-group subgroup left-coset reduction r_3^{prog}(G) <= [G:H]*r_3^{prog}(H) and CRT Z/10Z, Z/12Z; (4) Unconditional pure-integer zero-complex-number Meshulam-Roth on F_5^n (n*|A| <= 4*5^n for all n>=1), iterated L^{2^m} Cauchy-Schwarz sifting chain, Adjacent Ghost Window [3,64], F_2^n U^2/U^3 derivative-Fourier identities, all-degree polynomial annihilation Delta_h^d P=0, unconditional 2-step nilpotency [[g,h],k]=1 of Heisenberg H_3(Z), strict U^2 < U^3 < U^4 cubic-phase separation on F_2^3, exact Paley primes 97..197, Erdos #160 h(12)=3/h(13)=4, exact 2D corners c_2(Z/6Z)=15, unconditional Erdos-Selfridge MB5 round invariant & M_{BF}(3)=5, hypergraph packing LP weak duality with exact r_3(5)=4=LP_3^{01}(5) & r_3(9)=5, 3-AP saturation & container bounds, and exact S5 telescoping reciprocal sum sum_{m=2}^{M+1} 1/(m(m-1)) = M/(M+1) < 1.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, leanchecker --fresh Solution verified)
- **Library Entry Point:** `CampaignV63.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 9 core modules + Palomar Challenge/Solution (13 tracked Lean files, 308 declarations; 44/44 crown theorems audited via VerifyAxioms.lean strictly within [propext, Classical.choice, Quot.sound] with 0 sorry, 0 admit, 0 native_decide) pass Lean 4.36.0 lake build (0 warnings, autoImplicit=false, warningAsError=true), independent Ubuntu lake env leanchecker --fresh Solution (exit 0), AST-audited zero-float Python oracle scripts/verify_v63.py --with-lean (+ live negative sorry tamper rejection), sha256sum -c CHECKSUMS.sha256, and Ubuntu CI run #51155851164. Rankin k=8 and Tier-5 k=26..31 ceilings build on Zach Lewis's published multi-stage tower framework (explicitly credited) by certifying sharpened curvature and Stage-2 density components inside Lean 4. Erdos Problem #142 ($10K), integer r_3(N)/r_4(N)/r_k(N), Rankin asymptotic exponent 1/ceil(log_2 k), Lewis k=9..13, asymptotic Erdos #160, and asymptotic S1-S5 remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-battlespace-campaign-v63 && sha256sum -c CHECKSUMS.sha256 && lake build CampaignV63 VerifyAxioms Challenge Solution && lake env leanchecker --fresh Solution && python3 -I -B scripts/verify_v63.py --with-lean
```
