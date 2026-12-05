# Evidence & Falsification Dossier — `0TH-2026-024`

**Title:** Early State Exclusion in Perfect-State-Transfer Spin Chains: A Lean Formalization of the Seven-Site Criterion, Finite-Chain Examples, and Cluster-Ratio Asymptotics  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Information Theory / Spectral Theory / Mathematical Physics / Formal Verification  
**Version / Date:** `v1.1.0` (2026-11-27)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction; 6-kernel Lean 4.35.0, hard Batteries linter, live tamper comparator gate & 3-OS CI verified; LIVE Palomar Registry PALOMAR-2026-12-03-000079)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/spectral-eclipse-frontier |
| Pinned Git Submodule | `repos/spectral-eclipse-frontier` @ `780519d24c05d8e0c4170fa45508d9e7cb62367f` |
| GitHub Release | https://github.com/0thernes/spectral-eclipse-frontier/releases/tag/v1.1.0 |
| Frozen Archived PDF | `papers/0TH-2026-024_spectral-eclipse-frontier/Donahue_2026_spectral_eclipse_frontier.pdf` |
| Frozen PDF SHA-256 | `3cd4777fdb1af414d8573ff78ca993e431f49341bb8a0abe81e9b41b321950d4` |
| arXiv / Source Bundle SHA-256 | `5c40b01d8f3e279144792bf5f2037de4013198984138d6b9937940f96de9b812` |
| CI Verification Run | https://github.com/0thernes/spectral-eclipse-frontier/actions/runs/46054312867 |
| Software Heritage SWHID | `swh:1:snp:37fd5b55ad30a2e1cedc2949415bfacf4d5d1efc` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.24618573 |
| Palomar Registry | [`PALOMAR-2026-12-03-000079`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000079&version=1) |

## Core Result

Machine-checks a linked 10-theorem chain on quantum spin-chain Early State Exclusion (ESE) in Lean 4.35.0 / Mathlib v4.35.0 (52 explicit #print axioms, 572 exhaustively audited theorems strictly within [propext, Classical.choice, Quot.sound], 18 NonVacuity witnesses, 5 AdversarialTests refutations, hard zero-error Batteries runLinter gate, 3/3 live negative kernel rejections, live sorry-tamper comparator gate, and all 12 isolated Palomar comparator targets accepted by all 6 independent kernels inside bubblewrap on Ubuntu 24.04 CI run 46054312867 [con-leche/con-ron 43,947 decls, lean4lean, nanoda, Lean paranoid & default]; CI SLSA #73248445, Release v1.1.0 SLSA #73246430): (1) Complete dichotomies for 4x4, 5x5, and 6x6 symmetric PST chains plus universal even converse (Theorems 1-3); (2) Formalizes the seven-site amplitude criterion in Conjecture 4.1 of Escobar, Garcia, and Minenkova (arXiv:2507.18767v1) in both reduced integer and arbitrary real-scaled unreduced forms (Theorem 4); (3) Sharp even rupture N_crit^even = 8 (Theorem 5); (4) Critical 9x9 No-ESE Theorem for all 1 < b < c < d via 19 exact rational bivariate Bernstein certificates (Theorem 6); (5) Sharp 11x11 odd rupture threshold m >= 6 <=> M* = 12 via 5 global rational SOS certificates and a degree-8 positive polynomial (Theorem 7); (6) Three asymptotic regimes of the cluster ratio and its linear coefficient at r = R+1 (Theorem 8). Substitution into N = R+2r gives the arithmetic identity N = 3R+2. A threshold for early exclusion in arbitrary chains remains open; (7) An infinite non-symmetric staggered-field 5x5 complex-amplitude ESE family J_{a,b} with literal matrix eigenpairs, Schrodinger ODE fidelity, exact PST at pi, and exact complex ESE at pi/3 (Theorem 9); and (8) Exact Jacobi QGTL Fubini-Study metric g_tt = b_0^2, universal Mandelstam-Tamm ESE speed limit tau >= pi/(2*sigma), and exact ESE-ETE time-reversal duality (Theorem 10). Differentially cross-verified across 8 polyglot/quantum engines (0 mismatches across 13 chains: NASM AVX2+FMA + ISO C11, ISO C++20, Safe Rust #![forbid(unsafe_code)] std::thread, Zig 0.17.0 exact Q, Eshkol v1.3.6 native AD, Moonlab WASM 32-dim 5-qubit Trotter, vendored QGTL + Quantum-RNG, SymPy Sturm + 80-digit mpmath), paired with a git-locked pre-registered 4-arm 30-seed QRNG disorder study (post-Deviation #1 multi-bracket optimizer: all 4 arms exact 0.000 at eps=0; H1-H3 significant p_Holm = 0.0004; honest H4 null p_Holm = 0.9855), 3-OS CI (22/22 pytest incl. 1,000-case Hypothesis, 10/10 = 100% mutation kills, 0 ruff / 0 mypy --strict errors, 0 Dependabot alerts, 0 osv-scanner CVEs, 0 gitleaks leaks), 15/15 live Crossref/arXiv retraction-checked citations, 15-page 0-error/0-overfull AMS-LaTeX PDF + clean-room arXiv tarball, strict-CSP (script-src 'self') WCAG 2.2 AA GitHub Pages Observatory & Blueprint, LF manifest bound by DigiCert RFC 3161 (.tsr) + 3-calendar Bitcoin OpenTimestamps (.ots), Software Heritage baseline swh:1:snp:37fd5b55ad30a2e1cedc2949415bfacf4d5d1efc, 6 cumulative adversarial hardening cycles (47/47 R7 findings fixed), and 100.0% (78/78, Core 33/33) Build Standard v1.2.0 compliance.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 / Mathlib v4.35.0 (12 sorry-free module-header proof files + isolated Mathlib-only Challenge.lean [290 lines, 12 intentional sorry stubs] + sorry-free Solution.lean + VerifyAxioms.lean, autoImplicit = false, zero native_decide, hard zero-error Batteries runLinter CI gate; 52 explicit #print axioms + exhaustive Lean.collectAxioms audit across all 572 theorems strictly within [propext, Classical.choice, Quot.sound] + 18 NonVacuity witnesses + 5 AdversarialTests refutations + 3/3 live negative kernel elaboration rejections + live sorry-tamper negative comparator CI gate; all 12 isolated Palomar targets passed all 6 independent proof kernels inside bubblewrap on Ubuntu 24.04 CI run 46054312867 via lake comparator --config comparator.json --paranoid: Lean paranoid, lean4lean, nanoda, con-leche --verified [43,947 decls], con-ron --verified [43,947 decls], Lean default; Lean CI SLSA #73248445, Release v1.1.0 SLSA #73246430)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`
- **Additional Audit Scripts:** `lean/Challenge.lean, lean/SpectralEclipse/NonVacuity.lean, lean/SpectralEclipse/AdversarialTests.lean`

## Verification Boundary (Honest Epistemic Scope)

All 12 isolated Palomar targets covering Theorems 1-10 (52 explicit #print axioms, 572 exhaustively audited theorems, 18 NonVacuity witnesses, 5 AdversarialTests refutations, hard zero-error Batteries runLinter gate, 3/3 live negative kernel elaboration rejections, plus live sorry-tamper negative comparator gate) are kernel-checked in Lean 4.35.0 / Mathlib v4.35.0 strictly within [propext, Classical.choice, Quot.sound] across all 6 independent proof kernels inside bubblewrap on Ubuntu 24.04 CI run 46054312867 (zero sorry outside statement-only Challenge.lean, zero native_decide). Conjecture 4.1 originates from the unrefereed arXiv preprint arXiv:2507.18767v1; neither the source preprint nor this formal proof is peer reviewed. The 8-engine polyglot cross-parity, Moonlab 32-dim Trotter-Suzuki simulation, Eshkol AD, and pre-registered 4-arm QRNG disorder study (including Deviation #1 logged in DEVIATIONS.md and the honest H4 null p_Holm = 0.9855) are classical deterministic/statistical computations outside the Lean proof trust base (no physical quantum hardware is claimed). Explicitly affirms 0/2,000 overarching Mega-Atlas grand open problems retired; analytic converse classification of 9x9 chains with lambda_1 >= 3, analytic non-symmetric 4x4 classification, and higher-N staggered families remain OPEN. The corrected public catalog title matches the author’s Zenodo record (https://doi.org/10.5281/zenodo.24618573). The frozen PDF retains its original title, “The Spectral Eclipse Frontier: Complete Lean 4 Resolution of Conjecture 4.1, Sharp Even/Odd Rupture Thresholds, Universal 3R+2 Phase Transitions, Complex Staggered-Field Exclusion, and Exact Quantum Speed Limits”. Theorem 8 concerns the specified scalar ratio and the identity 3 × 2² = 12. Global threshold and higher-dimensional classification claims remain open. The seven-site result was already formalized publicly in October 2026 (https://github.com/the-omega-institute/trureturing/commit/bce200df7574a9563ae71efba97763ab0bd94c67). Interpreting the amplitude criterion for a physical chain uses the spectral parametrization. The source's general odd-order question is separate.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/spectral-eclipse-frontier && (cd lean && lake exe cache get && lake build SpectralEclipse Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake exe runLinter SpectralEclipse Solution && lake comparator --config comparator.json --paranoid) && python scripts/test_lean_negative.py && python scripts/check_readme_axioms.py --require-exhaustive && python -m pytest -v tests/ && python scripts/mutation_audit.py && python scripts/generate_manifest.py --verify && python scripts/stamp_timestamps.py --verify
```
