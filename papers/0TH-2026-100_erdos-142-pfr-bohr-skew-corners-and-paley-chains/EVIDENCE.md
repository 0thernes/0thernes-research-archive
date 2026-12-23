# Evidence & Falsification Dossier — `0TH-2026-100`

**Title:** Zero-Mathlib Lean 4 Formalization of Polynomial Freiman-Ruzsa over F_2^n, Bourgain Regular Bohr Sets and Kelley-Meka Spectral Positivity, Krachun's Multi-Prime Paley Chains Beyond 3/4, Skew-Corner Extremals, and 4-AP Sherali-Adams Round-2 Duals  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-pfr-bohr-skew-corners-and-paley-chains |
| Pinned Git Submodule | `repos/erdos-142-pfr-bohr-skew-corners-and-paley-chains` @ `ae4dc33c9559af6d021ddf1c521d1849deb890aa` |
| GitHub Release | https://github.com/0thernes/erdos-142-pfr-bohr-skew-corners-and-paley-chains/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-100_erdos-142-pfr-bohr-skew-corners-and-paley-chains/Donahue_2026_PFR_Bohr_SkewCorners_Krachun.pdf` |
| Frozen PDF SHA-256 | `2fdcb8ceb24edefbd883dac3354e9a748530c8fb7023f670847bba6ac2656d68` |
| arXiv / Source Bundle SHA-256 | `1393c9a6c28bc90ad9f8210529615c18144dabd5181291da3f5930e75a89fbe6` |
| CI Verification Run | https://github.com/0thernes/erdos-142-pfr-bohr-skew-corners-and-paley-chains/actions/runs/51419108290 |
| Software Heritage SWHID | `swh:1:snp:b8a1c5fd20ae4c6134f3d8043252d626e6f37444` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Centennial Tier-I zero-Mathlib Lean 4.36.0 formalization (14 Lean files, 20,578 lines, 594 declarations, 64/64 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 17/64 strictly choice-free, 14 Palomar Challenge/Solution targets, 8 non-vacuity and negative controls, Ubuntu CI #51419108290 SUCCESS passing lake build, 64/64 VerifyAxioms audit, leanchecker --fresh PFRFrontier & Solution, 83-check AST zero-float zero-ast.Div Python oracle + live Lean tamper test, and 33/33 sha256sum -c CHECKSUMS.sha256, DigiCert RFC 3161 TSA e3c289f2, 9-page 0-warning 0.00-pt AMS-LaTeX monograph) uniting four sovereign additive-combinatorics pillars connected to Erdos Problem #142 (R332-R335): (1) unconditional zero-Mathlib proof of Gowers-Green-Manners-Tao Polynomial Freiman-Ruzsa (Marton's Conjecture) over F_2^n via cleared-denominator integer tau-functional (eta=1/25), pure-Nat descent potential eliminating compactness, double Marton fibring, and 3-way cyclic entropic BSG (|T| <= 2 K^32); (2) Bourgain's (1999) Regular Bohr Sets on Z/NZ (pigeonhole, doubling, pure-Nat Vitali covering, existence, L^1 convolution smoothing, shift & 3-AP density transfer), choice-free physical-space Kelley-Meka (2023) spectral positivity sum_d (f o f)(d)^k >= 0 for ALL even and odd k >= 1 via exact sum-of-squares identity + L^2 sifting, and all-group Croot-Sisask (2010) L^(2p) almost-periodicity on Z/NZ; (3) world-first zero-Mathlib formalization of Dmitry Krachun's (Aug 2026, arXiv:2608.01325) multi-prime Paley-chain breakthrough crossing Ruzsa's 42-year-old 3/4 Furstenberg-Sarkozy barrier (Bezout/Euclid/FLT, Paley tournament antisymmetry for p = 3 mod 4, p-adic ranked-block lemma & cardinality, universal k-prime CRT + Archimedean gluing with zero pigeonhole loss, certification of all 10 Krachun Paley chains, and infinite-family theorem N^752 < |A|^1000 and N^3 < |A|^4); and (4) skew-corner theory (square-root-free Walsh-Fourier potential bound (n+1)|S|^2 <= 16|B|2^(3n) <= 16*16^n, two infinite lower families on F_2^n and Z/2mZ, Cayley clique-translate bounds, and 8 exact pure-kernel group determinations proving order-4 & order-8 non-isomorphic splittings 4<6 & 12<16, classical corner separation 5<12, phase dip 9>7<12, and first prime anomaly sc(Z/11Z)=15>11) plus universal all-p >= 3, all-n >= 1 analytic Sherali-Adams Round-2 duals on (Z/pZ)^n strictly beating LP_1 (9/13 < 3/4 on F_5^n), exact integer SA_R2 duals on [7], [11], [12], [13], and choice-free all-N 4-AP subadditivity 7 sum y <= (5N+12)D and 13 sum y <= (9N+48)D.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 14 Lean files, 20,578 lines, 594 declarations, 64/64 audited headline, control & Palomar Solution declarations strictly within [propext, Classical.choice, Quot.sound] with 17/64 strictly choice-free [propext, Quot.sound], Ubuntu CI #51419108290 SUCCESS passing lake build + 64/64 VerifyAxioms diff audit + independent leanchecker --fresh PFRFrontier & Solution + 83-check AST zero-float zero-ast.Div Python oracle & live Lean 4.36.0 negative tamper rejection + 33/33 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `PFRFrontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 14 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 64/64 declarations strictly within [propext, Classical.choice, Quot.sound] (17/64 strictly choice-free [propext, Quot.sound]); Ubuntu CI #51419108290 passes lake build, 64/64 VerifyAxioms diff audit, independent leanchecker --fresh PFRFrontier & Solution, 83-check AST zero-float zero-ast.Div Python oracle + live Lean tamper rejection, and 33/33 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA token CHECKSUMS.sha256.tsr (SHA-256 e3c289f2...) and Software Heritage permanent snapshot swh:1:snp:b8a1c5fd20ae4c6134f3d8043252d626e6f37444. Scope boundaries: PFR exponent over F_2^n is 32 (GGMT optimal is 12; torsion-free Z-PFR remains open); Krachun certified rational floor is 0.752 > 3/4 (paper limiting alpha_* = 0.752796...); skew-corner upper bound is O(4^n/sqrt(n+1)) (quasipolynomial bounds on Z/NZ are in Jaber-Lovett-Ostuni 2024). Classical and contemporary authors credited explicitly: Behrend (1946), Roth (1953), Szemeredi (1975), Furstenberg (1977), Sarkozy (1978), Ruzsa (1984), Sherali-Adams (1990), Bourgain (1999), Gowers (2001), Croot-Sisask (2010), Kelley-Meka (2023), Bloom-Sisask (2023), Pratt (2023), Pohoata-Zakharov (2024), Jaber-Lovett-Ostuni (2024), Gowers-Green-Manners-Tao (2025), and Krachun (2026). Erdos Problem #142 ($10,000), torsion-free Z-PFR, full Lean Kelley-Meka density-increment loop, and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-pfr-bohr-skew-corners-and-paley-chains && sha256sum -c CHECKSUMS.sha256 && lake build PFRFrontier Challenge Solution && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh PFRFrontier && lake env leanchecker --fresh Solution && python3 scripts/verify_pfr_frontier.py --tamper-test
```
