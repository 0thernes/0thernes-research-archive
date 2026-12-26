# Evidence & Falsification Dossier — `0TH-2026-121`

**Title:** All-Power Ranked CRT Lower Bounds, Exact k=4, D=5 Karp Potential Duals (7*r4(N) <= 4N + 16), Exact 2D Corners c2(Z/7Z) = 22, and the Infinite Non-Abelian Three-Way 3-AP Chasm in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Number Theory / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap |
| Pinned Git Submodule | `repos/erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap` @ `c839e6872d9fc9c38dbfaa03a0e0a37a9af25128` |
| GitHub Release | https://github.com/0thernes/erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-121_erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap/Donahue_2026_erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap.pdf` |
| Frozen PDF SHA-256 | `3e540e4dddd9b9aa909823f1f56aaed2483537fda6d7867585aea122012ee7ca` |
| arXiv / Source Bundle SHA-256 | `5e2676f0d40744a1a81c70709c6796b635147ba538cc1ce1679fa8329624839f` |
| CI Verification Run | https://github.com/0thernes/erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap/actions/runs/51987691493 |
| Software Heritage SWHID | `swh:1:snp:94c8cabc02543d5b3e88ae818574b2dc650d2d67` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Delivers four zero-Mathlib Lean 4.36.0 machine-checked pillars adjacent to Erdos Problem #142: (1) All-power (r >= 2) ranked CRT amplification unifying prime-power and semiprime free-digit lifts, a universal Fermat-prime oriented chain theorem, and tiny-vector scaled amplification, proving unconditional all-N density lower bounds alpha_4 >= 109/120 = 0.908333... > 0.9081031 (8 coprime moduli, strictly surpassing the optimal single-prime Ruzsa bound p = 17), alpha_6 >= 18/19 (10 coprime moduli), and alpha_3 >= 137/159 (squarefree composite m = 91 = 7 * 13); (2) Universal all-k rolling-window Karp potential dual engine certifying a 12,903-state k = 4, D = 5 potential across all 32,768 15-bit windows (h(0) = 16) to prove the unconditional all-N linear upper bound 7 * r_4(N) <= 4 * N + 16 (strictly sharpening 29 * r_4(N) <= 17 * N + 29 in both slope and additive constant) alongside exact plateaus beta_4(5..6) = 4/7, beta_3(4..8) = 4/9, and beta_5(1..4) = 4/5; (3) Universal all-dimension coprime CRT supermultiplicativity c_d(Z/(mn)Z) >= c_d(Z/mZ) * c_d(Z/nZ) (yielding c_2(Z/21Z) >= 88, c_2(Z/35Z) >= 220) and pure-kernel exact c_2(Z/7Z) = 22 via a 22-point witness and proved-sound AGL(1,7) 5-orbit branch-and-bound upper bound (798 nodes, zero native_decide); (4) Zero-Mathlib Lagrange power theorem x^|G| = e yielding universal odd-order equivalence SS3APFree <-> EqNe3APFree, the infinite all-m >= 3 dihedral three-way 3-AP chasm on D_{2m} (r_3^SS <= 1 + r_3(Z/mZ), exact r_3^prog = 2 * r_3(Z/mZ), linear r_3^{eq!=} >= m + 1 and >= m + 2 for even m >= 4), and a 13-group classification across orders 6..21 (39 kernel-checked witnesses, odd-order collapse F_21: 7 = 7 = 7). Ubuntu CI #51987691493 GREEN, SWHID swh:1:snp:94c8cabc02543d5b3e88ae818574b2dc650d2d67, 6-page 0-warning AMS-LaTeX PDF.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 56/56 audited declarations strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero admit, zero native_decide, zero maxHeartbeats/maxRecDepth overrides, Ubuntu CI #51987691493 SUCCESS passing lake build + Challenge typecheck + independent leanchecker --fresh Wave9Sovereign & Solution + live VerifyAxioms.lean README parity + AST zero-float zero-ast.Div Python oracle with live Lean tamper rejection + 35/35 sha256sum -c CHECKSUMS.sha256 + DigiCert RFC 3161 TSA)
- **Library Entry Point:** `Wave9Sovereign.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Four explicitly separated scopes (CLAIMS.md, STATEMENT_FIDELITY.md, LIMITATIONS.md): (1) All 56 headline declarations in Wave9Sovereign and Solution are unconditionally machine-checked by Lean 4.36.0 and leanchecker --fresh strictly within [propext, Classical.choice, Quot.sound] with zero Mathlib and zero native_decide; (2) Independent AST-audited zero-float zero-ast.Div Python oracle verifies all four pillars, scans all 10 proof files (6,674 lines, 0 forbidden constructs), and verifies live Lean kernel rejection of a false theorem; (3) For non-abelian orders 10..21 where exhaustive Lean upper bounds are not included (e.g., Q_12, Q_16, SD_16, M_16, F_21 upper bounds), Lean certifies the 39 lower-bound witnesses, universal dihedral/odd-order theorems, exact order-6/8 3-way bounds, and exact r_3^prog(D_6..D_18); (4) Erdos Problem #142 ($10,000), optimal alpha_r, asymptotic r_k(N), and asymptotic corner numbers remain strictly OPEN (0 / 2,000 grand problems retired). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap && sha256sum -c CHECKSUMS.sha256 && lake build Wave9Sovereign Solution VerifyAxioms && lake env lean -DwarningAsError=false Challenge.lean && lake env leanchecker --fresh Wave9Sovereign && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_wave9.py
```
