# Evidence & Falsification Dossier — `0TH-2026-028`

**Title:** Machine-Verified Closure of the Quantum Latin Square Cardinality Spectrum, Parity-Free MCISQLS Crystals, Genus-0 Quantum Geometric Manifold, and Exact MCOQLS Obstructions  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Information Theory / Combinatorial Design Theory / Differential Geometry / Formal Verification  
**Version / Date:** `v1.0.0` (2026-11-27)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; 6-kernel Lean 4.35.0 & 3-OS polyglot CI verified)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/quantum-latin-design-frontier |
| Pinned Git Submodule | `repos/quantum-latin-design-frontier` @ `c0ba7735c09a2d45aaa3c2dd295a6d294e43159d` |
| GitHub Release | https://github.com/0thernes/quantum-latin-design-frontier/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-028_quantum-latin-design-frontier/Donahue_2026_quantum_latin_design_frontier.pdf` |
| Frozen PDF SHA-256 | `112a637cb0dcc0d15ceb4205b0dced27fefc9adc1cf592619b5f2560495148d1` |
| arXiv / Source Bundle SHA-256 | `8aacadc4e2bcb557c38997c424fb97e9a14599b1ee0235efe89421441ab2cb69` |
| CI Verification Run | https://github.com/0thernes/quantum-latin-design-frontier/actions/runs/46047586056 |
| Software Heritage SWHID | `swh:1:snp:f247003902278120c8ab10cfdf96b63a541478f5` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24618576 |

## Core Result

Studies three linked 2026 problems in Quantum Combinatorial Design Theory across 15 machine-checked headline theorems + 7 constructive algebraic-field NonVacuity witnesses + 3 AdversarialTests refutations (25 audited declarations in zero-Mathlib Lean 4.35.0 strictly within [propext, Classical.choice, Quot.sound], accepted by all 6 independent proof kernels inside bubblewrap + live tamper-rejection gate on Ubuntu CI run 46047586056, Rekor 4150746681): (I) Gives a finite arithmetic inventory of 101 recipes for Table 6 of Zhang-Lv-Cao (arXiv:2607.19969v2), together with conditional and external construction evidence via exact Bjorck B_23 (c=528) and B_7 (c=41), Petrescu P_7(1) (c=45), real O(4) and Z_4-covariant comp(3,4) crystals, punctured arrays D_5(11) and D_5(20), and the general (k+1, k) QLS Bridge theorem; (II) Breaks the n = 2 (mod 4) barrier for MCISQLS(n) (Zhang-Cao arXiv:2609.24653v1) across every residue class mod 4 with exact crystals at n=7 (Q), n=8 ((1/6)Z[i,sqrt(5),sqrt(6)], 9-qubit 1-uniform S(A)=S(B)=S(C)=3 bits in Moonlab), n=9 ((1/6)Z[sqrt(5)] on Z_3 x Z_3), universal parity-free multiplicative closure, and the Eshkol-AD discovery that MCISQLS(7) is a genus-0 rational curve (t(t-1), t-1, t(t+1))/(2t^2 - t + 1) with exact Fubini-Study metric g_tt(t) = 4/(2t^2 - t + 1)^2, vanishing Berry connection A_t = 0, and projective geodesic arc length L = 4*pi/sqrt(7); and (III) Establishes the exact obstruction horizon for MCOQLS Construction 3.2 (Lv-Zhang-Cao arXiv:2609.29070v1): infinite even-cyclic Z_{2k} UNSAT, Lean/DRAT UNSAT across all 9 finite abelian groups of order 3..8 (9/9 CaDiCaL 1.9.5 DRAT proofs verified across 22,903 RUP/RAT steps in Safe Rust #![forbid(unsafe_code)]), and kernel-checked SAT witnesses for input groups F_9 = Z_3 x Z_3 (|span|=81) and Z_11 (|span|=121). Cross-verified across 9 independent engines (Lean 4.35.0, dual-ABI Win64/ELF64 x86-64 NASM ASM + C11 with ASan/UBSan + CBMC + libFuzzer, C++20, Zig 128-bit, Safe Rust DRAT, Eshkol v1.3.6 AD, Moonlab libquantumsim, QGTL, QRNG CHSH S=2.830830 + 10k mutant fuzzer, Python SymPy/Fraction/100-digit mpmath + Hypothesis), 16/16 live HTTP-200 non-retracted citations, 10-page 0.00pt-overfull AMS-LaTeX PDF + clean-room arXiv tarball, live WCAG AA GitHub Pages Blueprint, DigiCert RFC 3161 (.tsr) + Bitcoin OpenTimestamps (.ots), 3 full hardening cycles (47/47 findings resolved across all 10 R7 classes), and 76/76 (100.0%, Core 33/33) Build Standard v1.2.0 compliance.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 13 sorry-free Lean files plus statement-only PalomarChallenge.lean; 25 audited declarations across 15 headline theorems + 7 constructive algebraic-field NonVacuity witnesses + 3 AdversarialTests sharpness/mutation refutations strictly within [propext, Classical.choice, Quot.sound], zero native_decide; all 15 Palomar targets passed all 6 independent proof kernels inside bubblewrap on Ubuntu CI run 46047586056 via lake comparator --config comparator.json --paranoid + live sorry-tamper rejection gate: lean, leanchecker-paranoid, lean4lean [4,257 decls], nanoda, con-leche --verified [4,260 decls], con-ron --verified [4,260 decls]; SLSA Rekor 4150746681)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/PalomarChallenge.lean, lean/PalomarSolution.lean, lean/NonVacuity.lean, lean/AdversarialTests.lean`

## Verification Boundary (Honest Epistemic Scope)

All 25 audited declarations (15 headline theorems, 7 constructive algebraic-field NonVacuity witnesses over Q, Q(i), Q(sqrt(-3)), Q(sqrt(-7)), Q(sqrt(-23)), Q(sqrt(5)), Q(sqrt(5),sqrt(6),i), and 3 AdversarialTests refutations) are machine-checked in zero-Mathlib Lean 4.35.0 strictly within [propext, Classical.choice, Quot.sound] across all 6 independent kernels inside bubblewrap plus a live tamper-rejection gate on Ubuntu CI run 46047586056 (zero sorry outside PalomarChallenge.lean, zero native_decide). MCOQLS C3.2 UNSAT for Z_7, Z_2 x Z_4, and Z_2^3 is certified via CaDiCaL 1.9.5 DRAT proofs independently verified by our #![forbid(unsafe_code)] Rust RUP/RAT checker (9/9 groups of order 3..8, 22,903 steps) rather than inside the Lean kernel. Concrete C solutions for D_5(11)/D_5(20) (80-digit mpmath err <= 6.01e-81), genus-0 Fubini-Study metric g_tt & arc length 4*pi/sqrt(7) (100-digit err 0.0), 9-qubit Moonlab entropies S=3.0 bits, Eshkol AD, QGTL, and QRNG CHSH 10k mutation fuzzing are verified in Tier 3 oracles. Explicitly affirms 0/2,000 overarching Mega-Atlas grand open problems retired; primitive prime MCISQLS(p) for p >= 11 and non-abelian MCOQLS groups remain OPEN. Claims no external peer review or external DOI; Software Heritage Save Code Now awaits manual browser submission past Anubis PoW. The checked inventory theorem establishes arithmetic coverage. A concrete exact complex D_5(20) witness is required for the claimed all-order spectrum and is only numerical in this release. Construction 3.2 uses two input groups, giving output order |K||L|. The F_9 and Z_11 inputs already fit the source's Lemma 4.1. The smallest MCOQLS order and eventual existence at every order remain open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/quantum-latin-design-frontier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && lake comparator --config comparator.json --paranoid) && (cd native/rust && cargo clippy --all-targets -- -D warnings && cargo test --release && cargo run --release) && (cd native/zig && zig build test && zig build run) && python -m qldf.oracle --check-only && pytest && python scripts/check_readme_axioms.py && python scripts/audit_repo_consistency.py
```
