# Evidence & Falsification Dossier — `0TH-2026-064`

**Title:** Order-3 Prime Cubic-Residue Caps, Order-2 Witt Jet Supermultiplicativity, Logarithmic Circle Windows, and All-Degree Vandermonde Matroid Duality for Erdos Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Algebraic Number Theory / Formal Verification  
**Version / Date:** `v1.0.2` (2026-12-16)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-beal-order3-jet-windows |
| Pinned Git Submodule | `repos/erdos-142-beal-order3-jet-windows` @ `cd7322cc4fa095f9d8d169793f0b4f617ac531d5` |
| GitHub Release | https://github.com/0thernes/erdos-142-beal-order3-jet-windows/releases/tag/v1.0.2 |
| Frozen Archived PDF | `papers/0TH-2026-064_erdos-142-beal-order3-jet-windows/main.pdf` |
| Frozen PDF SHA-256 | `0707a0907a6de4e6f1978dbd7af8c404b35cb05d765f08fc1ec78c2f2dae7ad4` |
| arXiv / Source Bundle SHA-256 | `240a84c6e88f3ed011d6162e2538a397a8101792c05fa91ffcdcb1a5d4cc2e19` |
| CI Verification Run | https://github.com/0thernes/erdos-142-beal-order3-jet-windows/actions/runs/50680036283 |
| Software Heritage SWHID | `swh:1:snp:6046f0a7b451135f49418dbf4a1c800ccd400bb8` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Formalizes four algebraic-combinatorial bridges from OpenAI Dec 2026 [AT] and Beal Order-3 Prime preprints: (1) Beal Fig. 1.1 log circle window W(beta,R) scale invariance, additivity defect, 10^-8 bracket W(2,8) in (0.63629436, 0.63629437), and discrete harmonic sum H(2,8)=233911/352800; (2) order-2 jet ring Z[xi]/(xi^3), binomial lift, Beal Fig. 4.1 1/3-share transfer, universal Witt W_2(F_p) 3-AP carry law c in {-1,0,+1}, and strict carry supermultiplicativity (r_3(Z/9Z)=4=2^2 vs r_3(Z/25Z)=7>4 [+75%], r_3(Z/49Z)>=10>9); (3) constructive Eisenstein ring Z[omega], SoS Cauchy-Schwarz inequality proving H_3(p) is 3-AP-free iff p in {7,13,19} (sharp threshold p=19 vs 20) with H_3(13), H_3(19) extremal (21 primes 7<=p<=199 checked); (4) all-degree Vandermonde MDS cut-rank formula & duality U*_{D+1,k}=U_{k-D-1,k} across 9 regimes (1,024 cuts, 252 maximal minors).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, 6-kernel audited)
- **Library Entry Point:** `lean/PalomarSolution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 4 Palomar targets (33 audited declarations matched against lean/ExpectedAxioms.txt) kernel-verified across 6 checkers (lean, leanchecker --fresh, leanchecker-paranoid --fresh, con-leche, con-ron, Rust nanoda_bin: 3,625 decls) + live sorry-tamper rejection + dual zero-float Python Fraction verifiers (explicit Jacobi sums in Z[omega], exhaustive Z/19Z & Z/25Z branch-and-bound, 12/12 controls) + scripts/check_evidence.py & check_sources.py (CHECKSUMS.sha256, MANIFEST.sha256, SOURCE_MANIFEST.sha256) + Ubuntu CI #50680036283 & #50680036275 GREEN + SWHID swh:1:snp:6046f0a7b451135f49418dbf4a1c800ccd400bb8 (v1.0.2 tag also archived at swh:1:snp:cb6b22d4f3aef96cce38721f4189ca30b0c5f19a). Gauss cyclotomic eq. for p>199 cited from Berndt-Evans-Williams; Erdos Problem #142 remains open worldwide.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-beal-order3-jet-windows && python3 verify.py --controls && python3 verify_independent.py --controls && cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
```
