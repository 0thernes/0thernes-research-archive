# Evidence & Falsification Dossier — `0TH-2026-088`

**Title:** Six Unexplored Frontiers of Additive Combinatorics and Erdos Problem #142 in Zero-Mathlib Lean 4: Double-Exponential Fourier Roth & Varnavides, Croot-Sisask L2/L4 & Kelley-Meka Physical Sifting, 3D Corners & Complete Order 26-30 Non-Abelian Atlas, All-N k=4 Saturation, All-t Erdos #160 & 47 Consecutive Paley Primes (<=541), and Universal Fermat & D=8 Odd-Cycle Shannon Towers  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-unexplored-frontiers |
| Pinned Git Submodule | `repos/erdos-142-unexplored-frontiers` @ `35630914cc4ee41d7a2fd4200d58b18fe34a3d39` |
| GitHub Release | https://github.com/0thernes/erdos-142-unexplored-frontiers/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-088_erdos-142-unexplored-frontiers/Donahue_2026_erdos142_unexplored_frontiers.pdf` |
| Frozen PDF SHA-256 | `e31951412676363af868a5d1ac0f1b62a85989da08677f4f592621f611b0d65f` |
| arXiv / Source Bundle SHA-256 | `4e816bd46bed3a87f1320ca19ba3e05bf7876026d571c8dabed5016118ceeb6f` |
| CI Verification Run | https://github.com/0thernes/erdos-142-unexplored-frontiers/actions/runs/51276608170 |
| Software Heritage SWHID | `swh:1:rev:35630914cc4ee41d7a2fd4200d58b18fe34a3d39` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (16 files, 13,989 lines, 706 decls / 481 theorems [431 public], 64/64 audited declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh UnexploredFrontiers & Solution exit 0 in CI #51276608170, AST zero-float zero-ast.Div Python oracle 241/241 + live sorry/1=2 tamper rejection, 9-page 0-warning 0-overfull AMS-LaTeX monograph): (1) First zero-Mathlib Fourier-analytic integer Roth (1953) over exact Q(i) via Pythagorean rational unit-circle stepping (no Szemeredi Regularity Lemma!) with explicit double-exponential rothN0(D) <= 2^(2^(16384*D)) (r_3(N) = O(N/log log N), zero Classical.choice in bound!) + quantitative integer Varnavides supersaturation; (2) Combinatorial Croot-Sisask (2010, GAFA) L^2 & L^4 almost-periodicity + Fourier-free Kelley-Meka physical-space all-degree positivity, L^{2m}-sifting, and sharp 3-AP-free additive-energy excess over arbitrary finite abelian groups; (3) Strict 20->18 3D-corners LP integrality gap in (Z/3Z)^3, unconditional all-n 3*c_3(F_3^n) <= 2*27^n, brand-new infinite square-locking closed forms r_3^{eq}(D_{2m}) = m+1 (odd)/m+2 (even) (forall m>=3) & r_3^{eq}(Dic_{4m}) = 2m (odd)/2m+2 (even) (forall m>=2), and 7 brand-new exact order 26-30 non-abelian groups D_26(8,14), C_9 sdp C_3(8,8), D_28(12,16), Dic_28(8,14), D_30(8,16), C_3 x D_10(8,12), C_5 x S_3(8,10) completing 8/8 orders 26-30; (4) Unconditional all-N k=4 arithmetic-progression saturation 3(N-1) <= 2|A|^2 (zero linear error!) & 25(N-1) <= 18|A|^2; (5) Universal all-t Erdos #160 cyclic-lift theorem instantiated at h(43^t) <= 9^t (log_43 9 ~ 0.584182), h(41^t) <= 9^t, h(31^t) <= 8^t + 3 brand-new pure-kernel Paley-Sarkozy closures alpha(P_509)=9, alpha(P_521)=9, alpha(P_541)=11 extending unbroken formal coverage to 47 consecutive primes p=1 mod 4 <= 541; (6) Universal 2-parameter infinite odd-cycle Shannon tower alpha(C_n^{2b}) >= (j^2+1)n^{2b-2}, infinite Fermat tower alpha(C_{4^b+1}^{2b}) >= (4^b+1)^{2b-1} certifying Theta(C_65) >= 65^{5/6} > 32.416127400968 (beating 0TH-2026-084 & 0TH-2026-087) & Theta(C_257) >= 257^{7/8} > 128.437393344614, plus 8 zero-overlap D=8 records C_47, C_51, C_55, C_59, C_71, C_75, C_79, C_83.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 16 Lean files [15 proof files], 13,989 lines, 706 declarations / 481 theorems [431 public], 64/64 audited headline declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh UnexploredFrontiers & Solution exit 0)
- **Library Entry Point:** `UnexploredFrontiers.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 16 Lean files compile in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, pass VerifyAxioms.lean (64/64 declarations strictly within [propext, Classical.choice, Quot.sound]; rothN0_double_exp_upper uses [propext, Quot.sound]) and Ubuntu leanchecker --fresh UnexploredFrontiers & Solution (CI #51276608170 SUCCESS, Save Code Now request 2795055 accepted, swh:1:rev:35630914cc4ee41d7a2fd4200d58b18fe34a3d39), and pass AST-audited zero-float zero-ast.Div Python oracle (scripts/verify_unexplored.py --with-lean, 241/241 assertions + live sorry & 1=2 tamper rejection). Note on archive ID: the frozen v1.0.0 PDF/README carry the pre-registration draft tag 0TH-2026-087 prior to erdos-142-singularities-s1-s5-wave4 landing as 0TH-2026-087 during concurrent CI; 0TH-2026-088 is the authoritative archive ID. Sibling cross-checks are explicitly credited and never double-counted: c_3(Z/3Z)=18 & Heis_3(F_3)(9,10) to 0TH-2026-085, dihedral_prog_exact to 0TH-2026-084, Paley 449/457/461 to 0TH-2026-086, and simultaneous independent 3*c_3(F_3^n) <= 2*27^n alongside 0TH-2026-087; Erdos #160 explicitly notes Zach Hunter's sharper non-cyclic asymptotic bound N^{log 3/log 22 + o(1)}. Erdos Problem #142 ($10,000), asymptotic r_3/r_4/r_k, asymptotic Erdos #160, exact Theta(C_n) (n>=7), and Singularities S1-S5 remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-unexplored-frontiers && sha256sum -c CHECKSUMS.sha256 && lake build UnexploredFrontiers Challenge Solution VerifyAxioms && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh UnexploredFrontiers && lake env leanchecker --fresh Solution && python3 scripts/verify_unexplored.py --with-lean
```
