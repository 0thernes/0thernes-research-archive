# Evidence & Falsification Dossier — `0TH-2026-058`

**Title:** Bose-Fermi-Gentile Spectral Windows, Composite-Torsion Second-Order Widths, and Scored-Exterior Rigidity for Progression-Free Sets (Erdos Problem #142)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-bose-fermi-tensor-frontiers |
| Pinned Git Submodule | `repos/erdos-142-bose-fermi-tensor-frontiers` @ `d4e1266a28067de02cabaa0b4036a1ffa1481360` |
| GitHub Release | https://github.com/0thernes/erdos-142-bose-fermi-tensor-frontiers/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-058_erdos-142-bose-fermi-tensor-frontiers/main.pdf` |
| Frozen PDF SHA-256 | `02d2ca7713cfdb8abeef0760a51743599043d5b69c7d9253c02763450270eb1f` |
| arXiv / Source Bundle SHA-256 | `912e8dd05023e1aae1be1414df6c2d6cfffff3ec6dfbf74b037ea6d439512d53` |
| CI Verification Run | https://github.com/0thernes/erdos-142-bose-fermi-tensor-frontiers/actions/runs/49763382827 |
| Software Heritage SWHID | `swh:1:snp:f37446d449eebc7e7e230db39c0647317db27f62` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25295448 |

## Core Result

Establishes five self-contained, zero-Mathlib Lean 4.35.0 theorems linking Erdos Problem #142 and December 2026 Arithmetic Tensor Geometry (ATG): (1) p-Sieved Bose-Fermi-Gentile Spectral Window Duality uniting Fermi-Dirac (p=2), Bose-Einstein (p->inf), and Ellenberg-Gijswijt cap sets via Phi_1^(p)(z)=int_z^{pz} du/(e^u-1), Pade-[2/2] Taylor positivity (n-3)(n-4)>=2 proving strict decay Gamma_p/p -> alpha_BCC, and zero-float rational cubic ceilings for 11 primes p<=31; (2) unified D=1 linear and D=2 quadratic abelian code SNF cut-rank formulas, regular k-gon multiplier ladder 2cos(pi/k), and k=3/k=4 composite-torsion defects; (3) constructive Hypergraph-Turan slice-rank stability strictly dominating OpenAI [AT] Thm 8.3 everywhere via 32(8(N+M)^2-27NM)=(16M-11N)^2+135N^2>0, plus scored-exterior Vandermonde-Behrend tension and Problem 12.4 witness; (4) dual-number Fontaine jet ring Z[xi]/(xi^2), exact p-adic order-separation, and Universal Primorial Step-Divisibility P(floor(k/2))|d for r-full k-APs with sharp primitive odd-step witness (1,6084,12167)=(1^2,78^2,23^3); and (5) Universal Palindromic Even-Degree Barrier r_{D+2,D}(H)=1 for all even D>=2 proving gamma=1 unimprovability at (6,4),(10,8),(18,16).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Zero-Mathlib Lean 4.35.0 (20/20 build jobs, 0 warnings, autoImplicit=false, 0 sorry in Solution/PalomarSolution, 0 native_decide, audited across 3 Lean checker modes [lean, leanchecker --fresh, leanchecker-paranoid --fresh] + 3 independent export checkers [con-leche, con-ron, Rust nanoda_bin (3,249 decls)] + live sorry tamper rejection)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All five core theorems (T1-T5, 38 declarations) are 100% unconditional and machine-checked in zero-Mathlib Lean 4.35.0 across 3 Lean checker modes + 3 independent export kernels (con-leche, con-ron, Rust nanoda_bin) + live sorry tamper rejection, and cross-checked by dual zero-shared-code zero-float Python verifiers (12/12 adversarial controls rejected). Analytic integral identities and 50-digit alpha_BCC limits are proved in prose/mpmath; Corollary 3.2 and Theorem 5.2(3) conditionally bridge to OpenAI Dec 2026 unrefereed preprints [AT]/[EMW]. Unrefereed research preprint; Erdos Problem #142 remains open.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
python verify.py --controls && python verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
