# Evidence & Falsification Dossier — `0TH-2026-034`

**Title:** Yang-Baxter Perfect Tensors, Artin-Schreier and SL_4(Z) Braiding Rigidity, 42,437 Irreducible Pure-RUP No-Go Theorems, Global 7-CNOT Optimality, and a 25,600-Theorem Cycle-Set Equational Atlas  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Information Theory / Yang-Baxter Algebra / Proof Complexity / Formal Verification  
**Version / Date:** `v1.2.0` (2026-12-04)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/ybe-perfect-tensor-atlas |
| Pinned Git Submodule | `repos/ybe-perfect-tensor-atlas` @ `02a0661e8bb77767b458ccb4aa20c24dade14dce` |
| GitHub Release | https://github.com/0thernes/ybe-perfect-tensor-atlas/releases/tag/v1.2.0 |
| Frozen Archived PDF | `papers/0TH-2026-034_ybe-perfect-tensor-atlas/Donahue_2026_ybe_perfect_tensor_atlas.pdf` |
| Frozen PDF SHA-256 | `2aaee012eaff929a9ba6c64c33add12c61a4a6572ff7af296ce5e17ffd5b6621` |
| arXiv / Source Bundle SHA-256 | `30e2c1035a1873147a439e6ae3088ca9bb2c8de7662f3ae72d31dd8be3e34f18` |
| CI Verification Run | https://github.com/0thernes/ybe-perfect-tensor-atlas/actions |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2726315/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Proves universal dual-unitarity of every finite non-degenerate set-theoretic YBE solution (T1), exact collision-energy bounds K(r) in [d^2, d^4] with boundary equivalences (T2), universal irretractability of bi-Latin YBE gates (T3), Artin-Schreier p|m linear obstructions (T4), unimodular SL_4(Z) infinite AME(4,n^2) perfect-tensor family (T5), strict 4-tier entanglement hierarchy (T6), 100%-closed 160x160 = 25,600-theorem Cycle-Set Equational Atlas (T7), 42,437 strictly irreducible pure-RUP LRAT lambda-calculus no-go theorems closing general 2-unitary YBE solutions at d=3,5,6 directly inside Lean's kernel with 0 external SAT trust (T9a-c), and globally optimal 7-CNOT zero-X-gate synthesis over all 20,160 matrices of GL_4(F_2) (T10a-b), corroborated across C11, x86-64 ASM, C++20, Safe Rust, Zig, Eshkol LLVM, and Moonlab WASM.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 94 module files, 69,226 verified theorems, 70 audited declarations strictly within [propext, Quot.sound], 0 Classical.choice, 0 sorry, 0 native_decide; 42,437 irreducible pure-RUP LRAT lambda-calculus theorems + 25,600 Cycle-Set Atlas theorems; accepted by 6/6 independent kernels [lean, leanchecker, leanchecker-paranoid, con-leche, con-ron, nanoda_bin] + live negative tamper gates)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 69,226 Lean 4.35.0 theorems (70 flagship audited decls strictly in [propext, Quot.sound], 0 Classical.choice, 0 sorry) are checked across 6 independent kernels; Moonlab WASM, QGTL differential geometry, Eshkol float64 AD, and 80,000-state Haar Monte Carlo are numerical_approximation outside Lean. Claims 0/2,000 external grand mega-atlas problems retired. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/ybe-perfect-tensor-atlas && (cd lean && lake build && lake env lean VerifyAxioms.lean) && pytest -v
```
