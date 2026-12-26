# Evidence & Falsification Dossier — `0TH-2026-117`

**Title:** Odd Composite Residue-Window Automata and a New All-N Lower-Bound Record for Furstenberg-Sarkozy Sets (alpha = 0.758077208511)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Number Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-sarkozy-4b-window-automaton |
| Pinned Git Submodule | `repos/erdos142-sarkozy-4b-window-automaton` @ `01181be686e1d529fe65a704ed4c2142137bc0b7` |
| GitHub Release | https://github.com/0thernes/erdos142-sarkozy-4b-window-automaton/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-117_erdos142-sarkozy-4b-window-automaton/Donahue_2026_erdos142-sarkozy-4b-window-automaton.pdf` |
| Frozen PDF SHA-256 | `d196d561514eaca3206eb15513936c88306f1499bd22677c50739215ec089c88` |
| arXiv / Source Bundle SHA-256 | `deaff92dd49999a2626bc0e82822a4c96c29aad4e1da662ba4160f9527dab014` |
| CI Verification Run | https://github.com/0thernes/erdos142-sarkozy-4b-window-automaton/actions/runs/51984953552 |
| Software Heritage SWHID | `swh:1:snp:a97c0d6b24aeb51b7a7a6cf965b754e3d94413d6` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Introduces the Odd Composite Residue-Window Automaton Theorem (inductive all-depths lifting, exact integer Perron moment growth, and explicit finite-depth surpassing) and applies it to (5,43) (3-state, 51-branch, 5-window automaton, 2,089 bytes, 473,285x smaller than S17^6, exploiting the machine-checked uniqueness of the sole unimplied same5 edge (4,5)=((0,24),(0,22)) in Naslund's S17) and (19,23) (1-state, 3,645-branch, 8-window automaton, 156,310 bytes, 3,645x smaller than B437^2, governed by an exact 2-pair Pareto frontier with max(H-L) <= 0.95014 < 1). Combined with 6 odd Paley chains (3,7,11,31,59,103) and the 392-leaf binary first-return dictionary, establishes the new all-N Furstenberg-Sarkozy lower-bound record D(N) >= N^(0.758077208511 - o(1)) (Tao 4b), beating Don2026-4b-allN (0.758076596813) by +6.11698e-7 and Nas2026b (0.7580758318008816) by +1.37671e-6 while compressing the composite certificate by over 10,125x (37,423,594 words -> 3,696 branches). Zero-Mathlib Lean 4.36.0 Ubuntu CI #51984953552 GREEN, SWHID swh:1:snp:a97c0d6b24aeb51b7a7a6cf965b754e3d94413d6, DigiCert TSA 0xB075A7AC73D5E71AEDBE8280506F140D, 8-page 0-warning AMS-LaTeX PDF.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 44/44 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 26 zero-axiom and 3 propext-only, zero sorry, zero admit, zero native_decide, Ubuntu CI #51984953552 SUCCESS in 36s passing lake build + independent leanchecker on all 5 modules + verbatim VerifyAxioms.lean README parity + live Lean negative tamper rejection + AST-audited zero-float 2^160 Python oracle with 5 negative controls + 32/32 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `lean/SarkozyWindowAutomaton.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Three explicitly separated layers: (1) Lean 4.36.0 zero-Mathlib kernel proofs (44/44 declarations within [propext, Classical.choice, Quot.sound], zero sorry, Ubuntu CI #51984953552 SUCCESS, leanchecker PASS on all 5 modules, live tamper rejection) verify the general automaton lifting theorem, Perron induction, finite-depth crossing, S17 unique active same5 edge (4,5), all 5,745 (5,43) inequalities, (19,23) 2-pair Pareto dominance, all 6 Paley chains, distinctness/primality of all 11 prime supports, binary fixed-length crossing, and the global 9-component budget surplus; (2) AST-audited zero-float zero-division Python oracle verifies all 2,702,580 (19,23) edges, all 49,061 binary edges, exact 2^160 moment margins for all 9 components, depth-3 (5,43) and depth-2 (19,23) direct modular smoke tests, and 5 negative controls; (3) the classical CRT all-N embedding follows Krachun (2026) and Naslund (2026) as a paper proof in paper/main.tex. Erdos Problem #142 remains OPEN (0 / 2,000 grand problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-sarkozy-4b-window-automaton && sha256sum -c CHECKSUMS.sha256 && python3 scripts/verify_all.py && python3 scripts/check_readme_axioms.py && cd lean && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker SarkozyWindowAutomaton && lake env leanchecker Solution
```
