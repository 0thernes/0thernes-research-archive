# Evidence & Falsification Dossier — `0TH-2026-104`

**Title:** Zero-Mathlib Lean 4 Formalization of Erdos's Multiplication Table Theorem, Super-Kovacs omega(p^{3/2}) and Disjoint Baer Cones in AG(3, F_q), a Complete Two-Sided Sweep of Pach-Palincza on (Z/6Z)^n, and an All-Integer Composite Krachun-Naslund K_17 Furstenberg-Sarkozy Lift Beyond 0.7531  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift |
| Pinned Git Submodule | `repos/erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift` @ `de16d47ae03878b9e031cb5e0716e93b516051b9` |
| GitHub Release | https://github.com/0thernes/erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-104_erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift/Donahue_2026_superkovacs_ag3_pachpalincza_z6_and_krachun_lift.pdf` |
| Frozen PDF SHA-256 | `142cee0a141e121f65cee82ce394eb8c16bfd8d3ecc041f4154e78cb0967ed74` |
| arXiv / Source Bundle SHA-256 | `a2f0217fef3bbf125338349f0c428c30a0f4f3e6c0633b4ed55f2f58ede89ec6` |
| CI Verification Run | https://github.com/0thernes/erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift/actions/runs/51456147383 |
| Software Heritage SWHID | `swh:1:snp:64ffa07d9fe1f11aae6f261a8b1e2dd355cbbabf` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 four-pillar crown sweep (12 Lean files, 12,618 lines, 593 declarations, 16 Palomar targets, 47/47 audited declarations strictly within [propext, Classical.choice, Quot.sound], 23 non-vacuity and adversarial negative controls incl. pure-kernel prime 9,000,011, Ubuntu CI #51456147383 SUCCESS, DigiCert RFC 3161 TSA 23181cc1, SWH swh:1:snp:64ffa07d9fe1f11aae6f261a8b1e2dd355cbbabf, 10-page 0-warning 0.00-pt AMS-LaTeX monograph) uniting four breakthroughs surrounding Erdos Problem #142 (R356-R359): (1) pure-Nat formalization of Erdos's (1955) Multiplication Table Theorem M(X,Y) = o(XY) plus explicit 2-sieve M(X,Y) <= XY - (X/2)(Y/2); (2) all-prime Super-Kovacs omega(p^(3/2)) lower bound on affine line-free subsets of AG(3, F_p) beating Benedek Kovacs (May 2026, arXiv:2605.23437)'s (1/8)p^(3/2) by an unbounded omega(1) factor plus effective 1/7 > 1/8 beat for every prime p >= 9,000,000, paired with universal all-q^2 zero-deletion subfield (2x Kovacs) and 2-disjoint-Baer-subplane cone (q^6 - 2q^4 - 2q^3 + 2q + 1) theorems with concrete F_9 (516, 520) and F_25 (13846, 14136) realizations; (3) complete two-sided sweep of Pach-Palincza (2022) on (Z/6Z)^n via self-contained F_3^n Ellenberg-Gijswijt slice rank and exact affine m-subspace 3-AP supersaturation (zero Fox-Lovasz, zero removal lemma), yielding |A|*2500^n <= 4*14271^n (5.7084^n < 5.709^n) for ALL n >= 1 AND pure-kernel CRT-certified r_6((Z/6Z)^3) >= 118 > 117; and (4) generalized squarefree-modulus CRT + Archimedean rank gluing uniting Naslund's composite 215 = 5*43 17-point DAG K_17 with 9 Paley primes, binary-shift 24-bit 2^10 = 1024-th power interval certificates, and constructive geometric bracketing proving the ALL-INTEGER (for all N >= scaleOf(33095)) Furstenberg-Sarkozy lower bound N^7531 < |A|^10000 (> 0.7531 > Krachun's 10-prime limit 0.75279646 > Ruzsa's 3/4).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 12 Lean files, 12,618 lines, 593 declarations, 16 Palomar targets, 47/47 audited declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu CI #51456147383 SUCCESS passing lake build + leanchecker --fresh CrownSweep & Solution + 47/47 VerifyAxioms diff + AST zero-float zero-ast.Div Python oracle & 7/7 negative tamper tests incl. live Lean kernel rejection + check_readme_axioms.py + 36/36 sha256sum --strict -c CHECKSUMS.sha256)
- **Library Entry Point:** `CrownSweep.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 12 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 47/47 declarations strictly within [propext, Classical.choice, Quot.sound]; Ubuntu CI #51456147383 passes lake build, leanchecker --fresh CrownSweep & Solution, 47/47 VerifyAxioms diff, AST zero-float zero-ast.Div Python oracle + 7/7 negative tamper tests (incl. live Lean kernel rejection), check_readme_axioms.py, and 36/36 sha256sum --strict -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA 23181cc1 and permanent Software Heritage snapshot swh:1:snp:64ffa07d9fe1f11aae6f261a8b1e2dd355cbbabf (doi: null, no external DOI minted). Scope boundaries: quantitative (log p)^(delta/2) rate via Ford (2008) is explicitly an external paper-level analytic remark (not Lean-formalized); Erdos Problem #142 ($10,000) remains OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift && sha256sum --strict -c CHECKSUMS.sha256 && lake build CrownSweep Challenge Solution && lake env leanchecker --fresh CrownSweep && lake env leanchecker --fresh Solution && lake env lean VerifyAxioms.lean | diff -u audit_artifacts/verify_axioms_output.txt - && python3 scripts/verify_crown_sweep.py --tamper-test && python3 scripts/check_readme_axioms.py
```
