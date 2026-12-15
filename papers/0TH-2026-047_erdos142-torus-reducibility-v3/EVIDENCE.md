# Evidence & Falsification Dossier — `0TH-2026-047`

**Title:** Unconditional Pure-Kernel NoLine27 and Three-Dimensional Midpoint-Reducible Torus Density Bounds: M((Z/9Z)^3) <= 222 and v_3 <= 74/243  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Finite Affine Geometry / Formal Verification  
**Version / Date:** `v1.1.1` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-torus-reducibility-v3 |
| Pinned Git Submodule | `repos/erdos142-torus-reducibility-v3` @ `051d15abad1e4e360fa2f4512034e400dec4507f` |
| GitHub Release | https://github.com/0thernes/erdos142-torus-reducibility-v3/releases/tag/v1.1.1 |
| Frozen Archived PDF | `papers/0TH-2026-047_erdos142-torus-reducibility-v3/TorusReducibility_NoLine27_v1_1_1.pdf` |
| Frozen PDF SHA-256 | `14e74e44d9475a0dcb8452bbde9063bb8e79ff5af109af30f255a025ad8ed340` |
| arXiv / Source Bundle SHA-256 | `197a11baa405bb5afbf05fbbbf7a97fc5030f1635d3d8c93107c8a48f113de04` |
| CI Verification Run | https://github.com/0thernes/erdos142-torus-reducibility-v3/actions/runs/49581703136 |
| Software Heritage SWHID | `swh:1:snp:62f906f105f671afdfaaaef22cc61470deb223f9` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25242519 |

## Core Result

Proves NoLine27 (M(C_3^2 x C_9) <= 26) unconditionally inside zero-Mathlib Lean 4.35.0 via AGL(3,3) uniqueness of 9-caps and the 9-Cap Sumset Dichotomy, proves the F_3^3 affine-plane deficit inequality |T| <= 6 + sum delta(u) and global reduction NoPlane76 -> M((Z/9Z)^3) <= 222 and 243*|S| <= 74*(9m)^3 (v_3 <= 74/243 < 25/81), and certifies the sole remaining local hypothesis NoPlane76 via dual independent C++20 exhaustive verifiers (251,666,838 K_4 tuples -> 0 hits).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib zero-bv_decide Palomar v0.4 formalization (6 selected Palomar targets + 2 auxiliary declarations in Solution.lean, 0 sorry, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; verified across 5 independent kernels: lean, leanchecker, leanchecker-paranoid, con-leche --verified 59,122 decls, con-ron --verified 59,122 decls, nanoda_bin 60,557 decls; prior commit passed Palomar run 49481527162; 7/7 exact Python oracle; dual independent C++20 certification of NoPlane76)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

NoLine27 and the complete global reduction are 100% Lean-kernel checked across five independent kernels; the single remaining finite hypothesis NoPlane76 is certified externally by two independent C++20 programs rather than replayed inside Lean. Erdos Problem #142 remains strictly OPEN. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-torus-reducibility-v3 && lake build TorusReducible Solution VerifyAxioms && lake env lean VerifyAxioms.lean && python3 scripts/oracle_verify.py
```
