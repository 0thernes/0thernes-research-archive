# Evidence & Falsification Dossier — `0TH-2026-095`

**Title:** Multivariate Combinatorial Nullstellensatz, Chevalley-Warning, Erdos-Ginzburg-Ziv, Pollard-Vosper-Kneser-Freiman 3k-4, Ruzsa All-s Modeling, Katz-Koester-Shkredov Energy, All-Prime Affine Ovals, and Positional-Game Phase Inversions in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling |
| Pinned Git Submodule | `repos/erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling` @ `a831b8ca5cf79b51d4f2024eb0645fd8c81528e6` |
| GitHub Release | https://github.com/0thernes/erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-095_erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling/Donahue_2026_freiman3k4_vosper_nullstellensatz_and_ruzsa_modeling.pdf` |
| Frozen PDF SHA-256 | `02a7fbae1d885a2b91680d116067d665eab3c44c8cf7806f6c4a9a8828d6e81f` |
| arXiv / Source Bundle SHA-256 | `deb17f906fb659d6b136846d87be3eafd8a07d8cd1c42978cb4c2b1093ad7542` |
| CI Verification Run | https://github.com/0thernes/erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling/actions/runs/51342389125 |
| Software Heritage SWHID | `swh:1:snp:d7247a5eb9bf84bdb8d5b015ec32411135c2ec3a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (11 Lean files, 12,619 lines, 448 declarations / 314 theorems, 40/40 audited declarations strictly within [propext, Classical.choice, Quot.sound] with ruzsa_model_preserves_kAP_free & control_egz_tight_2n_minus_2 strictly choice-free and maker_breaker_exclusive 0-axiom, Ubuntu CI #51342389125 GREEN passing sha256sum -c CHECKSUMS.sha256, lake build, leanchecker --fresh across all modules, 40/40 axiom audit, and AST zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, 8-page 0-warning 0-overfull AMS-LaTeX monograph) across four sovereign zero-overlap pillars surrounding Erdos Problem #142: (1) complete multivariate Combinatorial Nullstellensatz (Alon 1999) for all primes p and dimensions n, polynomial Cauchy-Davenport, Erdos-Heilbronn for distinct sets and restricted sumset A +^ A (|A +^ A| >= min(p, 2|A| - 3)), Chevalley-Warning (single polynomial and multi-polynomial system), and all-n Erdos-Ginzburg-Ziv (for all n >= 1 via prime + multiplicativity induction); (2) Pollard t-fold sumset theorem (all t, p), Vosper inverse Cauchy-Davenport theorem (all primes p, classifying |A + B| = |A| + |B| - 1 <= p - 2 into arithmetic progressions), Kneser cyclic sumset theorem (all m >= 1 via DeVos 2013 convergent descent), and Freiman's 3k - 4 theorem over Z (|A + A| = 2|A| - 1 + b with b <= |A| - 3 implies max(A) - min(A) <= |A| + b - 1, gcd-normalized); (3) Ruzsa all-s modeling lemma (all s >= 2, explicit modulus N > |sA - sA| yielding a Freiman s-isomorphism onto Z/NZ), universal choice-free k-AP-free transfer for all k >= 3 and s >= k - 1 with zero coprimality side conditions, Katz-Koester inclusion and sumset-difference energy boost, Schoen-Shkredov higher-energy hierarchy (E_2, E_3, E_4, E_k), and explicit REDUCTION_ONLY Ruzsa-KM bridge; and (4) all-odd-prime affine ovals arc(AG(2, p)) = p + 1 and Qvist tangent parity (all odd primes p >= 3), AG(2, 2) hyperoval contrast, zero-axiom Maker-Breaker exclusivity, universal Hales-Jewett/Beck Pairing Strategy Theorem, exact pure-kernel Breaker-First threshold M_BF(3) = 10, cyclic 4-AP non-monotonic phase inversion (Z/7Z Breaker 21 L -> Z/8Z Maker 18 L -> Z/9Z Breaker 27 L), and Fano-skewed {0,1,2,4} vs 4-AP triple phase inversion & Z/8Z density paradox (Breaker wins Maker-First on 32 skewed lines via 1-node antipodal pairing [(0,4),(1,5),(2,6),(3,7)] while Maker wins Breaker-First on 18 4-AP lines), together with six sharp negative controls and non-vacuity witnesses.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files [9 proof + Challenge.lean + VerifyAxioms.lean], 12,619 lines [12,489 non-Challenge lines], 448 declarations / 314 theorems, 40/40 audited flagship & control declarations strictly within [propext, Classical.choice, Quot.sound] with ruzsa_model_preserves_kAP_free and control_egz_tight_2n_minus_2 strictly choice-free [propext, Quot.sound] and maker_breaker_exclusive using 0 axioms, Ubuntu CI #51342389125 SUCCESS passing sha256sum -c CHECKSUMS.sha256 + lake build + leanchecker --fresh across all modules + 40/40 axiom audit + AST zero-float zero-ast.Div Python oracle & live Lean tamper rejection)
- **Library Entry Point:** `InverseFrontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 11 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; VerifyAxioms.lean audits 40/40 flagship & control declarations strictly within [propext, Classical.choice, Quot.sound] (ruzsa_model_preserves_kAP_free and control_egz_tight_2n_minus_2 use strictly [propext, Quot.sound]; maker_breaker_exclusive uses 0 axioms); Ubuntu CI #51342389125 passes sha256sum -c CHECKSUMS.sha256, lake build, leanchecker --fresh on all modules, 40/40 axiom audit, and AST zero-float zero-ast.Div Python oracle with live Lean kernel tamper rejection; Software Heritage minted permanent snapshot swh:1:snp:d7247a5eb9bf84bdb8d5b015ec32411135c2ec3a. Classical authors credited explicitly: Alon (1999), Alon-Nathanson-Ruzsa (1995/1996), Chevalley (1935), Warning (1935), Erdos-Ginzburg-Ziv (1961), Pollard (1974), Vosper (1956), Kneser (1953), DeVos (2013), Freiman (1959), Ruzsa (1994), Katz-Koester (2010), Schoen-Shkredov (2013), Qvist (1952), Segre (1955), Hales-Jewett (1963), and Beck (2008). Erdos Problem #142 ($10,000), higher-doubling Freiman-Ruzsa (K >= 3) over Z, general Ruzsa-KM density bounds (marked REDUCTION_ONLY), exact M_BF(4), and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling && sha256sum -c CHECKSUMS.sha256 && lake build InverseFrontier Challenge Solution && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution && python3 scripts/verify_inverse_frontier.py --tamper-test
```
