# Evidence & Falsification Dossier — `0TH-2026-043`

**Title:** Fifty Machine-Checked Omni-Domain Discoveries for Erdős Problem #142: Zero-Mathlib Lean 4.35.0 Formalizations Across Six Structural Pillars  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Spectral Graph Theory / Finite Geometry / Algebraic Topology / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-14)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-fifty-omni-frontier-discoveries |
| Pinned Git Submodule | `repos/erdos-142-fifty-omni-frontier-discoveries` @ `4f02e4fefd8421377ba0c373d4681f71aec0b406` |
| GitHub Release | https://github.com/0thernes/erdos-142-fifty-omni-frontier-discoveries/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-043_erdos-142-fifty-omni-frontier-discoveries/Donahue_2026_Erdos142_Fifty_OmniFrontier_Discoveries.pdf` |
| Frozen PDF SHA-256 | `5dc292e929d7f41e8e68a46546d3139ddfa6882c939f295a16a9d474663898b8` |
| arXiv / Source Bundle SHA-256 | `6e5ee2a8a08a7b88c4c2e602445b3aec9484b0a78391ce22abf3f64fa4f8722e` |
| CI Verification Run | https://github.com/0thernes/erdos-142-fifty-omni-frontier-discoveries/actions/runs/49475781054 |
| Software Heritage SWHID | `swh:1:snp:d4221794b97bafa9200f84c3a32fdde53a434dc4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25224624 |

## Core Result

Establishes, verifies in exact integer/rational arithmetic (65/65 pytest), and formally machine-checks 50 distinct discoveries (D01-D50) for Erdos Problem #142 across six structural pillars: anisotropic mixed-radix Behrend ellipsoids (1.7143x matched-N gain, D02), controlled-carry cyclic tensors (2.0x gain over C4, D03), exact r_4(F_5^2)=11 with universal k>=4 slice-rank median-degree involution barrier (D07), exact symplectic Pauli Doily W(3,2) (15 pts, 15 lines, max ovoid 5, max line-free 10, D12), universal all-k (prime and composite) second-difference block induction expanding block windows up to 45.55x at k=101, M=1001 (D14), propext-only reduced Euler sign flip of Delta_3(5..8) = (-1, 0, +1, -2) (D26), exact constant-1 Generalized von Neumann 3-AP control (D29), choice-free constructive Ruzsa triangle inequality and sharp 3-AP-free floor |A+A|>=3|A|-3 (D30), universal all-k Varnavides on Z/pZ (D31), exact all-k D-flow <-> N-flow sandwich (D32), exact-integer biclique Renyi-2 purity law (D33), complete Chandra-Furst-Lipton 3-party NOF equivalence (D34), balanced s-split infinite tracking achieving tau*(k) ~ (1-1/sqrt(k))^2 -> 1 (D36), universal zero-carry Szekeres Klein-bottle immunity for all crystals T_m (D38), strict +1-monotonicity refutation (5->6) and universal +2-pairing for Avoider-Enforcer games (D40), complete linear-window classification and N=2k-1 parity fracture (D41), Euclidean p=2 shell optimality over all L^{2m} norms (D46), exact AGL(1,F_p) cross-ratio orbit completeness yielding p(p-1)x Lasserre-3 compression (D48), and six-pillar unification (D50).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib Palomar formalization (12 Lean files, 50 discoveries Solution.D01-D50, 16 non-vacuity witnesses, 12 formal adversarial counterexamples, 0 sorry, 0 custom axioms, 0 native_decide, 40/50 strictly choice-free with D26 strictly [propext], 50/50 within [propext, Classical.choice, Quot.sound]; verified across 5/5 ABI-compatible independent C++ and Rust kernels plus 4/4 live tamper tests and live Ubuntu GitHub Actions SLSA CI)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains strictly OPEN; no asymptotic formula for r_k(N) or asymptotic exponent improvement over Kelley-Meka or Leng-Sah-Sawhney is claimed. All 50 discoveries pass 5/5 ABI-compatible independent Lean 4.35.0 kernels (lean, leanchecker-paranoid, con-leche, con-ron, nanoda_bin) across Solution, NonVacuity, and AdversarialTests; the local lean4lean.exe binary embeds 4.35.0-nightly-2026-09-06 and exhibits an external release-.olean header ABI mismatch documented in LIMITATIONS.md. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/1,900 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-fifty-omni-frontier-discoveries && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean) && python scripts/test_tamper.py && python scripts/verify_all_50.py && pytest -v
```
