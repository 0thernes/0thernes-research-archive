# Evidence & Falsification Dossier — `0TH-2026-120`

**Title:** Machine-Checked All-k D-Flow Duals, 4c Binary Half-Rank Obstructions, Exact Sarkozy Extremals r_sq(1..50), Affine Plane Crowns r_4(F_5^2)=11 and r_5(F_7^2)=22, and Erdos #160 Transfers in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Finite Geometry / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-triple-crown-dflow-cube-and-obstruction-engine |
| Pinned Git Submodule | `repos/erdos-142-triple-crown-dflow-cube-and-obstruction-engine` @ `c330d2595a41358d7e0f4e9e926188027bc6aa2a` |
| GitHub Release | https://github.com/0thernes/erdos-142-triple-crown-dflow-cube-and-obstruction-engine/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-120_erdos-142-triple-crown-dflow-cube-and-obstruction-engine/Donahue_2026_erdos142_triple_crown_dflow_cube_and_obstruction_engine.pdf` |
| Frozen PDF SHA-256 | `ea65046ace5d7a95695c40e645e6267d6649f4d0c061b86d7ffe06b54f53b7b9` |
| arXiv / Source Bundle SHA-256 | `9f40ab4695d9d5dc8d9d13207d4cb1d7ff61fd25f91857970cba0898a31fe301` |
| CI Verification Run | https://github.com/0thernes/erdos-142-triple-crown-dflow-cube-and-obstruction-engine/actions/runs/51987660636 |
| Software Heritage SWHID | `swh:1:snp:3340d4220be5bfc9872a4f6afedbbb03b0b8118b` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Delivers six zero-Mathlib Lean 4.36.0 pillars (43 audited standard-axiom declarations, leanchecker --fresh PASS, Ubuntu CI #51987660636 GREEN, SWH swh:1:snp:3340d4220be5bfc9872a4f6afedbbb03b0b8118b, DigiCert TSA bffc8712): (1) universal all-k D-flow zero-padding (k-1)(N+D_N)<=kN, byte-packed O(1) GMP potential duals proving exact beta_3(1..8) and beta_4(1..3) without native_decide, and zero-Mathlib Erdos #3 dyadic reciprocal-sum bridge; (2) constructive 0-choice binary observability rank-nullity budget 2^d <= 2^m |ker(M)|, finite-grid coarea, universal rank-1-even spectral obstruction 4^d(T_eff^d 1)_i <= (19 S)^d locking C > 2.097 > 2 across all n-state machines, carry-rectangle counterexample + all-base carry guards, and correlated cap dominance; (3) constructive 0-choice tag-fibered cap-set product over F_3^{m+n}, all-N pure-integer multinomial weight-entropy bound, codimension-1 affine hyperplane label-extension dichotomy (Group52), and pure-kernel 20-pt Pellegrino cap in F_3^4; (4) universal all-(B,k,w) square-difference locality obstruction via q=B^w+1, CRT/Ruzsa powering (65^103 < 7^221 < 65^104), and pure-kernel exact Furstenberg-Sarkozy extremals r_sq(1..50) (OEIS A030193, 763-node non-circular clique-cover tree); (5) end-to-end pure-kernel geometric proofs of BOTH exact r_4(F_5^2)=11 and exact r_5(F_7^2)=22, universal all-prime 3D parallel-plane deficit-square ceiling (r_3(F_3^3)=9, r_4(F_5^3)<=49, r_5(F_7^3)<=144), and pure-kernel 42-pt F_5^3 (775 lines) & 104-pt F_7^3 (2,793 lines) cube witnesses + supersaturation transfer; (6) exact Erdos #160 transfers 2N<=c r_4(N) and M<=c r_3(M) (3M<=2N+1), exact finite anti-substitution separation chi_4(4..34)=2 < 3 = h(4..12), and non-vacuity/adversarial negative controls.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 43/43 audited declarations strictly within [propext, Classical.choice, Quot.sound] with solve_C2 and solve_C3 using 0 Classical.choice, zero sorry, zero admit, zero native_decide, Ubuntu CI #51987660636 SUCCESS passing lake build + independent leanchecker --fresh TripleCrown & Solution + verbatim VerifyAxioms.lean README parity + AST zero-float zero-ast.Div Python oracle with 3 live Lean tamper rejections + 30/30 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `TripleCrown.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Strictly separates machine-checked Lean 4 theorems from open problems: (1) Zero-Mathlib Lean 4.36.0 (43/43 declarations strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero native_decide, leanchecker --fresh PASS, Ubuntu CI #51987660636 SUCCESS) certifies all six pillars and Palomar C1-C6; (2) AST-audited zero-float zero-ast.Div Python oracle (scripts/verify_triple_crown.py) independently verifies every witness, dual, and finite extremal and confirms 3 live Lean tamper rejections; (3) Exact 3D cube values r_4(F_5^3) in [42,49] and r_5(F_7^3) in [104,144] remain bracketed; (4) Erdos #142, Erdos #3, Erdos #160 asymptotics, 4a cap-set constant, 4b Sarkozy exponent, 4c sub-2 Behrend constant, and C07 all-state closure remain strictly OPEN (0 / 2,000 grand problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-triple-crown-dflow-cube-and-obstruction-engine && sha256sum -c CHECKSUMS.sha256 && lake build TripleCrown Challenge Solution VerifyAxioms && lake env leanchecker --fresh TripleCrown && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_triple_crown.py
```
