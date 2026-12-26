# Evidence & Falsification Dossier — `0TH-2026-116`

**Title:** Wave-9 Attack in Zero-Mathlib Lean 4: D-Flow All-N Transfer, Matrix Half-Rank Spectral Obstruction, M03/M04 Counterexamples, Geometric r5(F7^2)=22, and Companion Bridges  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Finite Geometry / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges |
| Pinned Git Submodule | `repos/erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges` @ `a8f532ec481a3bb2be540231871b2f493481b2ed` |
| GitHub Release | https://github.com/0thernes/erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-116_erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges/Donahue_2026_Wave9Attack_DFlow_C07_M03Mix_M04Cubic_TripleCrownBridges.pdf` |
| Frozen PDF SHA-256 | `065038e1970287f9cefe48e219072ee996d7aa4210c83a5ab95cd6a11f48c15a` |
| arXiv / Source Bundle SHA-256 | `d0b7b50542a8490600085785420049ae69517088a10f7d232dc51a992c4c6baf` |
| CI Verification Run | https://github.com/0thernes/erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges/actions/runs/51984059453 |
| Software Heritage SWHID | `swh:1:snp:5ec4a956e6fd3a541d4e90d37e4a10c9aed5386e` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar monograph (Ubuntu CI #51984059453 SUCCESS, leanchecker --fresh PASS, SWHID swh:1:snp:5ec4a956e6fd3a541d4e90d37e4a10c9aed5386e, 8-page 0-warning Tectonic AMS-LaTeX PDF + clean-room arXiv tarball, DigiCert TSA 7ec13a50) proving: (1) all-k all-N D-flow sandwich at D_N = floor((N-1)/(k-1)), universal graph potential dual, pure-kernel exact staircase beta_3(1)=beta_3(2)=2/3 > beta_3(3)=1/2 > beta_3(4)=4/9, all-odd-prime affine-line orbit gate, and deterministic 3-uniform alteration gate; (2) C07 chord trapezoid & concavity sag, QRat Bernstein positivity, signed memory non-double-counting, signed-defect cancellation, and zero-Real zero-log Group 32 matrix half-rank spectral obstruction 2*pL^2 < qL^2 (lambda < 1/sqrt(2)); (3) arbitrary-fiber weighted 4th-moment inequality, unit-consistent M03 relative mixing, pure-integer F5 quadratic Gauss-sum rank decay, all-m anisotropic cubic norm-form counterexample A_m in F5^{2m+4} (#AP4 = 5^{4m+2} + 4*5^{3m+2}), and fixed high-rank-filter obstruction (R >= 6r+24, m = 2r+6); (4) purely algebraic inv7 zero-SAT Lean 4 proof of r_5(F_7^2) = 22 (crediting Bouyukliev-Cheon-Maruta-Okazaki 2020 doi:10.3390/math8030320 and noting parallel 0TH-2026-114) plus all-m M04 F7 cubic (77/81)^m and 1183/2401 spread obstruction; (5) exact F3^8 ternary dichotomy and 4a/4b thresholds, zero-Mathlib Erdos #3 dyadic Abel bridge, unconditional all-N Erdos #160 r3-density transfer floor((2N+1)/3) <= h*r_3(floor((2N+1)/3)) + evacuation + N=9 witness, 168-digit May20 margin + floor-copy lift, modular tag-orbit reduction, and Family159 m=10 ratios.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files / 6,366 L / 195 thms / 115 defs, 75/75 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 26 zero-Classical.choice and 3 zero-axiom, zero sorry, zero admit, zero native_decide, Ubuntu CI #51984059453 SUCCESS passing lake build + leanchecker --fresh Wave9Attack & Solution + verbatim VerifyAxioms.lean parity + AST zero-float Python oracle & live negative tamper rejection + 36/36 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave9Attack.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, zero sorry, zero native_decide, 75/75 audited declarations strictly within [propext, Classical.choice, Quot.sound]) with Ubuntu CI #51984059453 SUCCESS, independent leanchecker --fresh PASS, AST zero-float Python oracle with live Lean tamper rejection, and permanent Software Heritage snapshot swh:1:snp:5ec4a956e6fd3a541d4e90d37e4a10c9aed5386e (doi: null). Scope boundaries: Erdos Problem #142 ($10,000), Erdos Problem #3 ($5,000), optimal asymptotics of Erdos Problem #160 h(N), asymptotic r_k(N) over Z, and global polynomial U^s inverse theorems over Z remain OPEN WORLDWIDE (0 / 2,000 grand problems retired). r_5(F_7^2)=22 explicitly credits published finite-geometry prior art Bouyukliev et al. (2020) doi:10.3390/math8030320 (also independently formalized in 0TH-2026-114). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges && sha256sum -c CHECKSUMS.sha256 && lake build Wave9Attack Challenge Solution VerifyAxioms && lake env leanchecker --fresh Wave9Attack && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave9_attack.py
```
