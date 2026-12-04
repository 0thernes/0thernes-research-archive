# Evidence & Falsification Dossier — `0TH-2026-033`

**Title:** Beyond Circles in Circles: Tropical Parent-State Dominance, Quadirectional Topological Hinge Conduits, and Quandle-Braided Synthetic-Dimension Quantum Transport  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Discrete Geometry / Tropical Algebra / Higher-Order Topological Photonics / Rack & Quandle Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-03)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/quadirectional-topological-conduit |
| Pinned Git Submodule | `repos/quadirectional-topological-conduit` @ `426bbc8163b52af4887ea00dcc0c686fa2461a45` |
| GitHub Release | https://github.com/0thernes/quadirectional-topological-conduit/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-033_quadirectional-topological-conduit/Donahue_2026_quadirectional_topological_conduit.pdf` |
| Frozen PDF SHA-256 | `bbe79b38282a32f2372f01dc19e83f5e0f290d436328a76cafdab4c1f82738e2` |
| arXiv / Source Bundle SHA-256 | `6e3c14155b3369578723261cbec2eb8303eead8689033746fb7c96c558277420` |
| CI Verification Run | https://github.com/0thernes/quadirectional-topological-conduit/actions/runs/47295889261 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2724413/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Resolves open multistep tropical parent-state dominance for equal-circle packing (555tery/quandle-orbit-series Issue #113: constructive all-k same-radius dominance proof + minimal n=2 tropical Lean refutation + safe-Rust Euclidean counterexample at b=3.80 -> b'=0.20), proves Polya's 1954 square-waveguide bound (Lean Lambda<=300, Rust Lambda<=10,000), non-circular 3:2 PMD splitting (+68.07% vs 0.00% disk/square), exact Z[i] BBH quadrupole Clifford algebra, corner hinge eigenstates, and 4x4 non-reciprocal zero-backscattering circulator S_quad (93.88 dB isolation @ N=8, +57.76 dB vs 1/N^2, K=200 chiral-disorder sweep, 1,997.89x QGTL critical metric peak at r=1, native Eshkol autodiff dDelta/dr=-2*sqrt(2)), universal rack kink automorphism and kink-orbit fibre subrack closure vs naive-fibre counterexample (Issues #5 & #13), zero inter-orbit leakage under arbitrary braid words w in B_m, BCNW Q5.7 depth sharpness 2=1+1, Soloviev derived-rack separation from mpl=infinity, Zig exhaustive order-4 rack census (331,776 tables -> 114 racks) & O(n^2) pruning decay (64.50% -> 0.00%), Tsotchke Moonlab WASM 6-qubit 20-step orbit shielding (100.0000% retained vs 77.19% circular crosstalk) & 2.000-bit entanglement, synthetic-dimension 512-channel conduit blueprints (unfabricated design_spec), Lovasz C5 superadditivity & BSST boosts, and pre-registered paired QRNG-vs-PRNG null confirmation (p_Holm=1.000, Deviation D1 logged). Verified across 6/6 Lean kernels (88 thms, 0 Classical.choice), 8 native/quantum engines (C11==x86-64 ASM 0 mismatches + Clang UBSan), 15/15 pytest, 21/21 live Crossref DOIs, 15-page 0-warning AMS-LaTeX PDF, DigiCert RFC 3161 .tsr + 3-calendar Bitcoin .ots, GitHub Pages, SLSA attestation (run 47295893694), SWH 2724413, and 100.0% (74/74) Build Standard v1.2.0 compliance.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 six-kernel Palomar formalization (zero Mathlib, 11 module files, 88 verified theorems, 54 audited declarations strictly within [propext, Quot.sound], 10 zero-axiom theorems, 0 Classical.choice, 0 sorry, 0 native_decide; accepted by 6/6 independent kernels [lean, leanchecker --fresh, leanchecker-paranoid --fresh, con-leche --verified, con-ron --verified, nanoda_bin] + live negative tamper test rc=1)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 88 Lean 4.35.0 theorems (54 audited in dist/AXIOMS.txt: 10 zero-axiom, 44 in [propext, Quot.sound], 0 Classical.choice, 0 sorry) are kernel-checked across 6/6 independent kernels; general non-tiling Polya conjecture and Euclidean R_21 global optimality remain OPEN (0/1,900 external mega-atlas grand problems claimed retired); C++23 BBH/Helmholtz/BSST, vendored MIT Moonlab WASM v1.2.1 (CPU statevector, no QPU), vendored MIT QGTL, Eshkol autodiff, and QRNG null benchmark are float64 numerical_approximation outside Lean; Si3N4/TFLN prism and 6 GHz cryo BBH bus blueprints are analytical/simulation-backed unfabricated design_spec. Not peer reviewed; AI-assisted under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/quadirectional-topological-conduit && (cd lean && lake build && lake env lean Challenge.lean && lake env lean VerifyAxioms.lean) && uv run python scripts/check_readme_axioms.py && uv run python scripts/verify_hashes.py && uv run python scripts/stamp_timestamps.py --verify --negative-test && uv run --with pytest --with pyyaml --with jsonschema pytest -v
```
