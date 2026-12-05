# Evidence & Falsification Dossier — `0TH-2026-027`

**Title:** Spectral Geometry of Nonlocal Stabilizer Entropy and Two-Qudit Magic: Machine-Checked All-N Bounds, Fano-7 Duality, Rank-2 Majorization, and Cubic-Trace Pareto Frontiers  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Information Theory / Combinatorics / Number Theory / Formal Verification  
**Version / Date:** `v1.1.0` (2026-11-27)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; 6-kernel Lean 4.35.0 & 3-OS CI verified; LIVE Palomar Registry PALOMAR-2026-12-05-000004)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/nonlocal-magic-spectral-frontier |
| Pinned Git Submodule | `repos/nonlocal-magic-spectral-frontier` @ `9bf524a31abc4f42c27b96198c3618157ffc3bfc` |
| GitHub Release | https://github.com/0thernes/nonlocal-magic-spectral-frontier/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-027_nonlocal-magic-spectral-frontier/Donahue_2026_nonlocal_magic_spectral_frontier.pdf` |
| Frozen PDF SHA-256 | `c50b277e6b559cfc02c243441d626464b911230112e5791a13c16c3ff099cbc3` |
| arXiv / Source Bundle SHA-256 | `743339ee0e3dc15170f08cca8ef1afc7393e6bca45349068750290d24e22bf67` |
| CI Verification Run | https://github.com/0thernes/nonlocal-magic-spectral-frontier/actions/runs/46055547571 |
| Software Heritage SWHID | `swh:1:snp:de43e715a87ea52ef52400c827cab59313d5a1f9` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24618571 |
| Palomar Registry | [`PALOMAR-2026-12-05-000004`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000004&version=1) |

## Core Result

Addresses four interconnected research problems from the 2026 nonlocal stabilizer entropy (Sierant arXiv:2609.13106v2) and two-qudit maximal magic (Knipfer et al. arXiv:2607.07197v1) literature, verified in zero-Mathlib Lean 4.35.0 (39 audited declarations strictly within [propext, Classical.choice, Quot.sound], verbatim #print axioms verified in README.md, all 6 independent proof kernels + live tamper-rejection gate green on Ubuntu CI run 46055547571) and a 9-engine cross-language differential verification harness: (I) Unconditional all-N universal gap B20(r,s) <= 3*N_CB(n;r,s) proving c_1 <= log_2(3) ~= 1.58496 bits (60.4% additive / 5.33x multiplicative tightening over Sierant Thm. 3 c_1 <= 4 bits) via AG(3,2) 56-basis matroid elimination, Myhill-Nerode minimal backward automata (6/12/21/44 states, 370x speedup), and asymmetric-D half-open dyadic trees (60/212/1084/2769 leaves), sharpened in zero-dep Rust to K_4 = 5/2 (1.32193 bits, 41,522 leaves) and bracketed below by Lean-proved Jacobsthal closed forms (85/37), super-Jacobsthal r=43 (N4=1,487,389), and exact r <= 2^20 sweep maximizer r=175,629 (N4=413,828,458,373,169,667,113, log_2 of the bounding-functional ratio >= 1.20109 bits); (II) Complete 210/210 Fano-7 rank-7 LP duality (119 rows, 640 denominator-12 duals), strict cut necessity of pair5 and blossom6, and the scalar implication mHat = 2q at d=8, assuming the commutator relation and bSum = 0; (III) Exact all-16 Pauli majorization and discrete Karamata convex majorization for 1+1 rank-2 states over any linearly ordered field F (all alpha > 1), plus formalized Finding H-002 3-kink concavity counterexample [5,5,4,2,2,2] (14 > 13 at k=3) obstructing naive M >= 2 proofs; (IV) Explicit finite-field cubic-trace two-qudit family |Psi_cubic(p,nu)> for every prime p >= 5 with a finite-field Hessian criterion in Lean and a manuscript derivation of M_2 = ln(p^4/(2p^2-1)), and exact Schmidt spectrum ((2/p)^((p-1)/2), 1/p, 0^((p-1)/2)) with S_1 = log_2(p)-(p-1)/p, reproducing Knipfer et al. Table 2 Max 1 at p=5 and proving sharpness at p=3. Cross-verified across 9 engines + 1,000-random-case cross-language FNV-1a batch digest (8e2db2e22fee224a across Python, Rust, C11, Zig) + brute-force reference/naive_oracle.py (0/1,000 mismatches), 20/20 3-OS pytest (1,000-case Hypothesis on both oracle.py & eshkol_eval.py, 8/8 real source mutants killed, 0 ruff / 0 mypy --strict / 0 cppcheck), live CBMC bounded model checking (3 symbolic entrypoints), C++20 -O0/-O3 bit-identical parity, SHA-256-locked 10-seed pre-registered study (power 1.0000, true-null control H0_null p=0.8840, Holm-Bonferroni p=4e-4 across H1-H3, raw CSV), 14/14 live HTTP-200 non-retracted citations, 0-warning/0.00pt AMS-LaTeX PDF + clean-room arXiv tarball, DigiCert RFC 3161 (.tsr) + 3-calendar OTS (.ots), SWH swh:1:snp:de43e715a87ea52ef52400c827cab59313d5a1f9, and 75/75 (100.0%, Core 32/32) Build Standard v1.2.0 compliance.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 39 audited declarations across Solution.lean [18], PalomarSolution.lean [14], and NonVacuity.lean [7, including nontrivial positive-objective Fano-7 witness pillar2_nontrivial_nonvacuous_witness at cb_val=2] strictly within [propext, Classical.choice, Quot.sound], zero sorry outside PalomarChallenge.lean, zero native_decide, zero _native, verbatim #print axioms checked byte-for-byte in README.md; all 6 independent kernels passed inside bubblewrap on Ubuntu CI run 46055547571 via lake check --paranoid & lake comparator --config comparator.json --paranoid + live tamper-rejection gate: lean, leanchecker-paranoid, lean4lean [3,927 decls], nanoda, con-leche --verified [3,930 decls], con-ron --verified [3,930 decls]; SLSA build provenance verified)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/PalomarChallenge.lean, lean/PalomarSolution.lean, lean/NonlocalMagic/NonVacuity.lean, lean/NonlocalMagic/AdversarialTests.lean`

## Verification Boundary (Honest Epistemic Scope)

All 39 audited declarations (18 Solution + 14 Palomar + 7 NonVacuity) are machine-checked in zero-Mathlib Lean 4.35.0 strictly within [propext, Classical.choice, Quot.sound] across all 6 independent kernels plus live tamper-rejection gate on Ubuntu CI run 46055547571 (zero sorry outside PalomarChallenge.lean, zero native_decide, zero _native). Tighter K_4 = 5/2 (41,522 leaves) and r <= 2^20 maximizer r=175,629 are [EXACT-COMP] in zero-dependency Rust/C11/Zig/Python outside Lean; transcendental log_2/ln evaluations are [PAPER-PROOF] verified to 80 digits in mpmath; C++20 d=16 probe, Eshkol AD, pinned QGTL+QRNG, pinned Moonlab 1.2.1 WASM, and pre-registered 10-seed Monte Carlo study are [NUMERICAL] (no quantum hardware claimed; v1.0.0 pre-registration drafting amendment permanently disclosed in DEVIATIONS.md & ERRATA.md). The sharp logarithmic rank-bound factor within [1.20109, 1.32193] bits, operator-level pair5/blossom6 bounds for n >= 4, multi-block M >= 2 rank-2 majorization, and global optimality over all two-qudit states remain explicitly [OPEN]. Retires 0/2,000 historical Mega-Atlas grand problems; release DOI https://doi.org/10.5281/zenodo.24618571. The physical CAR step and the complex-state purity and Schmidt-spectrum interpretations require arguments outside the compared propositions. The Sierant trace bounds and the computational-basis count share a factor 1/d², which cancels in the ratio. The later v2 release https://doi.org/10.5281/zenodo.24619091 gives 3 B20 <= 7 N_CB in Lean and B20/N_CB <= 2.2992 in Rust. A lower witness for B20/N_CB constrains that bounding functional. A physical lower bound on the optimized entropy gap would require a state and the corresponding optimization argument.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/nonlocal-magic-spectral-frontier && (cd lean && lake build --wfail && lake build PalomarChallenge && lake env lean VerifyAxioms.lean && lake check --paranoid && lake comparator --config comparator.json --paranoid) && (cd native/rust && cargo clippy --all-targets -- -D warnings && cargo test --release && cargo run --release -- --json) && (cd native/zig && zig build test && zig build -Doptimize=ReleaseFast && ./zig-out/bin/magic_zig) && ruff check python/ reference/ scripts/ tests/ examples/ paper/scripts/ && mypy python/nonlocal_magic/ reference/ && python examples/quickstart_demo.py && pytest -v tests/test_all.py && python scripts/check_readme_axioms.py
```
