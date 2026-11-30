# Evidence & Falsification Dossier — `0TH-2026-030`

**Title:** Structural Boundaries, Dual-Certified Automaton Flows, Opposite Saturation Laws, and Polytope Blindness Around Erdős Problem #142  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Ramsey Theory / Formal Verification / Convex Optimization  
**Version / Date:** `v1.2.0` (2026-11-30)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-frontier-dossier |
| Pinned Git Submodule | `repos/erdos-142-frontier-dossier` @ `77ce03f6d182d4a4fa39148e961cc563518c000a` |
| GitHub Release | https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/v1.2.0 |
| Frozen Archived PDF | `papers/0TH-2026-030_erdos-142-frontier-dossier/NEON4_ERDOS142_WHITE_PAPER.pdf` |
| Frozen PDF SHA-256 | `bd6d5951d21f09cdab4c01b28b3fe0e2a2bfb520948c1b90b6b522c7a2f8688e` |
| arXiv / Source Bundle SHA-256 | `None` |
| CI Verification Run | https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/46456825642 |
| Software Heritage SWHID | `https://archive.softwareheritage.org/api/1/origin/save/2709894/` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Dual-certified exact bounded-difference plateau beta_3(19..26)=8/27 (V=14,273,328, non-Cantor period-27 witness), beta_4(7..10)=6/11, beta_5(6)=11/17, beta_6(1..4), exact entropy I_3(1..52) and universal state identity |V(k,D)|=I_k((k-1)D); zero-Mathlib Lean 4.35.0 resolution of Opposite Erdos #142 for k=3 to Theta(sqrt N) and k=4 sandwich [ceil(sqrt N), N^{log_5 3}] matched by exact monotone Rust s_3(1..65) and s_4(1..44); zero-Classical.choice proof of strict three-tier polytope/SDP blindness LP_1 (2/3) > SA_2^full (>=4/7) > SoS_2+SA_2^full (>=1/2) >> o(N); zero-Classical.choice formal refutation of Erdos142Patched.lean Nat.log2 truncation; exact positional k-AP games (discovering odd-parity non-monotonicity in Avoider-Enforcer and Waiter-Client k=3); Wave 4 12-error external transcript forensic audit + 12 zero-Classical.choice Lean theorems & 314 exact Rust records settling Holographic Membranes (r_3^partial(N)=4 for all N>=5), Simultaneous Midpoint Erosion (1-step collapse), Monotone Permutations (r_k^perm(N)=N), refuting Option B / Carryless XOR (r_3^xor(N)>=floor(N/2), 17/31 at N=31), and establishing Klein-bottle Cantor survival (N=41), Braid/Prime-Omega o(N) bounds, syndetic gap barrier, and Option D greedy through N=5000; exact integer Behrend Horizon N=27^11 and Salem-Spencer continuum [1, 2^{log_3 2}]; and an 848-file 6-seat forensic audit.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 (zero Mathlib, 40/40 audited theorems strictly standard axioms, 29/40 zero Classical.choice [12/12 Wave 4], leanchecker exit 0, NegativeTamperTest exit 1)
- **Library Entry Point:** `lean/Neon4Erdos142.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Erdos Problem #142 remains OPEN (0 grand conjectures retired). All 40 Lean 4.35.0 theorems are kernel-checked (leanchecker exit 0, 0 sorry, 0 custom axioms, 29/40 zero Classical.choice); exact Rust beta_k(D), I_3(1..52), s_3(1..65), s_4(1..44), positional games, 314 Wave 4 variant records, and Kronecker Behrend counts are exact deterministic integer/rational certificates with live negative tamper rejection; float64 Lee-Yang roots, DFT bias, Gowers norms, and R^2 curve fits are explicitly tagged numerical_approximation. Not peer reviewed; AI-assisted (Gemini 4 Neon) under human direction.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-frontier-dossier && (cd lean && lake build --wfail && lake env lean VerifyAxioms.lean && lake env leanchecker Neon4Erdos142) && python3 lab/verify_all_probes.py && sha256sum -c CHECKSUMS.sha256
```
