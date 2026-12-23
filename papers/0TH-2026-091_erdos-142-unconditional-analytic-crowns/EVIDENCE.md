# Evidence & Falsification Dossier — `0TH-2026-091`

**Title:** Unconditional Analytic, Preprint, Sub-Square-Root, and Exact Extremal Crowns for Erdos Problem #142 in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-unconditional-analytic-crowns |
| Pinned Git Submodule | `repos/erdos-142-unconditional-analytic-crowns` @ `c9108b495baa4848452c7e10135c2bf1ce915886` |
| GitHub Release | https://github.com/0thernes/erdos-142-unconditional-analytic-crowns/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-091_erdos-142-unconditional-analytic-crowns/Donahue_2026_erdos142_unconditional_analytic_crowns.pdf` |
| Frozen PDF SHA-256 | `2e50021be198942a08d861026c47eb9f20edb3b967c3b5c3bd69051eb9b2619c` |
| arXiv / Source Bundle SHA-256 | `73a5554f61bbbd0939c0add1e5ea92874162d06f236e01dcbddae39745717e87` |
| CI Verification Run | https://github.com/0thernes/erdos-142-unconditional-analytic-crowns/actions/runs/51302814165 |
| Software Heritage SWHID | `swh:1:snp:0c45beb9d709bf8fa6d744e1ada4729feea6f12a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (20 files, 20,179 lines, 1,167 decls / 528 theorems, 50/50 audited declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & UncondCrowns exit 0 in CI #51302814165, AST zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, 8-page 0-warning 0-overfull AMS-LaTeX preprint) establishing five unconditional pillars across six Erdős #142 frontiers: (1) zero-Mathlib weighted Szemeredi Regularity Lemma, Triangle Counting Lemma, Ruzsa-Szemeredi Triangle Removal, Solymosi 2D Corners over arbitrary finite abelian groups, cyclic groups, and integer grids, and qualitative Roth over all finite abelian groups and Z; (2) zero-Mathlib unconditional Behrend (1946) sphere lower bound for all N>=16 (N <= |A| * 2^(4*isqrt(log2 N)+3)*isqrt(log2 N)) paired with unconditional Gaussian-rational stereographic Fourier Quantitative Roth |A|*log2(log2 N) <= 2080*N for all N>=1 (double-exponential threshold 2^(2^(1040*D)), 15.7x tighter exponent constant than 0TH-2026-088); (3) Leng-Milicevic physical sifting extraction, Cushman-Glidewell square energy identity, Rudin sqrt(2NB) bound, Congruum 24|d, exact cyclotomic ring Z[zeta_7], and 5-AP U^4 Generalized von Neumann over scale-2/3-invertible FinAbGroup and F_7^n; (4) zero-Mathlib Erdos (1932) proof of Bertrand's Postulate (primorial <= 4^n, Legendre formula, forall n>=1 exists prime n < p <= 2n) combined with F_p irreducible cubic norm colorings (Shi-Dong 27p) and dyadic-bucket Behrend ABBA elimination to prove unconditionally for ALL N that Erdos Problem #160 admits sub-square-root colorings h(N) <= N^(1/4 + eps) (forall q>=1, exists N0, forall N>=N0, exists K, K^(4q) <= N^(q+4)); and (5) exact pure-kernel closure r_3^prog(Heis_3(F_5)) = 25 (closing 0TH-2026-084's 25..30 bracket via 2-orbit slice-6 classification, pointwise-slice-0-fixing sigma_{u,t}, and dual 3-partner refutation streams), exact 4-AP Maker-Breaker Maker-first threshold M_MF(4) = 13 (universal pairing-strategy soundness + 62-node Breaker tree on N=12 + 1,153-move Maker stream on N=13), and a literal-tree base-16 packed vertex-coloring refutation engine (PaleyColorCore) independently cross-checking Paley p=449..521, c_3(Z/3Z)=18, and C_{4k+1} D=4 & C_69/C_73/C_77 D=8 Shannon records without double-counting prior registrations.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 20 Lean files, 20,179 lines, 1,167 declarations / 528 theorems, 50/50 audited crown & Challenge/Solution declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & UncondCrowns exit 0)
- **Library Entry Point:** `UncondCrowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 20 Lean 4.36.0 files compile cleanly without Mathlib (autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats); VerifyAxioms.lean audits all 50/50 crown and Palomar Challenge/Solution declarations strictly within [propext, Classical.choice, Quot.sound]; Ubuntu CI #51302814165 passes full build, verbatim 50/50 axiom audit, taskset -c 0 lake env leanchecker --fresh Solution, lake env leanchecker UncondCrowns, sha256sum -c CHECKSUMS.sha256, and AST zero-float zero-ast.Div Python oracle with live Lean tamper rejection; DigiCert RFC 3161 TSA (0f148b9d6281dca6) and Software Heritage snapshot swh:1:snp:0c45beb9d709bf8fa6d744e1ada4729feea6f12a recorded. Prior work explicitly credited with zero double-counting: Szemeredi (1978), Ruzsa-Szemeredi (1978), Solymosi (2003), Roth (1953), Behrend (1946), Gowers (2001), Erdos (1932), Shi-Dong / Hunter for Erdos #160 N^(1/4+o(1)), 0TH-2026-084 for Heis_3(F_5) 25..30 bracket, 0TH-2026-085 for c_3(Z/3Z)=18, 0TH-2026-086 for independent integer Regularity/Roth and Paley 449..461, 0TH-2026-087/089 for C_{4k+1} D=4 and C_69/C_73/C_77 D=8 Shannon, 0TH-2026-088 for independent integer Fourier Roth (2^(2^(16384*D))) and Paley 509..521, and 0TH-2026-090 for all-k Z/NZ GvN. Erdos Problem #142 ($10,000), Erdos Problem #160 (exact asymptotic order of h(N)), Kelley-Meka's exp(-c(log N)^(1/12)) bound, and general odd-prime r_3^prog(Heis_3(F_p)) remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-unconditional-analytic-crowns && sha256sum -c CHECKSUMS.sha256 && lake build UncondCrowns Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && lake env leanchecker UncondCrowns && python3 scripts/verify_uncond_crowns.py --tamper-test
```
