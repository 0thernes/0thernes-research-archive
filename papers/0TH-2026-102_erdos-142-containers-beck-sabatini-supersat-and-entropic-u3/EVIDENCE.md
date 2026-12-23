# Evidence & Falsification Dossier — `0TH-2026-102`

**Title:** Hypergraph Containers, Biased Maker-Breaker Games, Class-2 Non-Abelian Transfer, Supersaturation Shockwaves, and Entropic U^3 / Knapp Paraboloid Identities in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-containers-beck-sabatini-supersat-and-entropic-u3 |
| Pinned Git Submodule | `repos/erdos-142-containers-beck-sabatini-supersat-and-entropic-u3` @ `151fcee3727425a71cb778849ab6f7a63e2a29f2` |
| GitHub Release | https://github.com/0thernes/erdos-142-containers-beck-sabatini-supersat-and-entropic-u3/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-102_erdos-142-containers-beck-sabatini-supersat-and-entropic-u3/Donahue_2026_containers_beck_sabatini_supersat_and_entropic_u3.pdf` |
| Frozen PDF SHA-256 | `dc7893acaa3703fe759e0bcfdeed93b44b20a7c183ac476e28a89c8c4730de2d` |
| arXiv / Source Bundle SHA-256 | `372f69dea75b24d527d42899c440be34cb7fba65cbd0a6efdba5e7dd2fdb6398` |
| CI Verification Run | https://github.com/0thernes/erdos-142-containers-beck-sabatini-supersat-and-entropic-u3/actions/runs/51446102956 |
| Software Heritage SWHID | `swh:1:snp:4464d3532a36ccdff2c48e0f06b92b2bf224bc3a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 formalization (11 Lean files, 9,714 lines, 294 proved theorems, 69/69 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 8 choice-free, 15 Palomar Challenge/Solution specs, 10 paired positive/negative controls, Ubuntu CI #51446102956 SUCCESS passing lake build, leanchecker --fresh FrontierSplit & Solution, 69/69 VerifyAxioms verbatim README sync, 255-check AST zero-float zero-ast.Div Python oracle + live Lean tamper test, and 35/35 sha256sum -c CHECKSUMS.sha256, DigiCert RFC 3161 TSA 2d1ce2d1, SWH swh:1:snp:4464d353, 8-page 0-warning 0.00-pt AMS-LaTeX monograph) uniting five zero-overlap pillars surrounding Erdos Problem #142 (R346-R350): (1) Kleitman-Winston (1982) graph containers, Balogh-Morris-Samotij (2015) 3-uniform hypergraph container Scythe algorithm with pure-fingerprint decoding bms3Decode, and Yang (arXiv:2611.39808) two-stage deferred-constraint counting with pure-kernel Z/7Z separation (22 < 43 < 128); (2) cleared-integer biased (1:q) Maker-Breaker game semantics, zero-axiom exclusivity ([propext]), Beck (1981) (1:q) Breaker and pair-degree Maker potential criteria, Erdos-Selfridge (1973), exact all-(n,k) biased k-AP thresholds with n-independent Delta_2 <= C(k,2), and exact pure-kernel transition b*(AP_3(5)) = 2; (3) universal non-abelian subgroup-coset transfer, Sabatini (arXiv:2611.14464) class-2 nilpotent commutator order bound N <= |A| |D|^r, unconditional all-moduli transfers on Heis_3(Z/pZ) (all p >= 2) and D_{2m} (all m >= 1), and pure-kernel S_3 refutation of left-coset invariance for equation-style 3-APs (0 vs 6); (4) exact linear and all-k Varnavides-Ruzsa (1959) quadratic supersaturation, pure-kernel non-monotonic N=3..10 threshold-edge 3-AP shockwave f_3(N, r_3(N)+1) = (1,2,4,2,1,1,2,1), exact asymmetric 4-AP U^3 decoupling T_4^8 <= N^12 U^3(f_3)^8 (gcd(6,N)=1), first-prime Z/5Z off-diagonal 4-AP overtake (90 > 81 = 3^4), all-even-N 1/8 and universal all-N >= 4 density >= 1/196 cyclic off-diagonal 4-AP avoidance; and (5) zero-real zero-log pure-Nat exponentiated Shannon/Gibbs/CMI information engine deriving 3D Loomis-Whitney and universal entropic U^3/U^4 KL positivity vs. pure-kernel Z/11Z linear spectral-positivity failure (T_4(chi_11) = -40, T_4(s_{Q11}) = -39), plus elementary Gauss-sum-free all-odd-prime proof of exact additive energy E_2(Lambda_p) = p^11+p^8-p^7 and 3-AP count #3AP(Lambda_p) = p^7+p^6-p^5 for Hiep Han (arXiv:2612.35167) discrete Knapp paraboloid Lambda_p in F_p^5.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 11 Lean files, 9,714 lines, 294 proved theorems, 69/69 audited headline, control & Palomar Solution declarations strictly within [propext, Classical.choice, Quot.sound] with 8 strictly choice-free, Ubuntu CI #51446102956 SUCCESS passing lake build + leanchecker --fresh FrontierSplit & Solution + 69/69 VerifyAxioms README diff audit + 255-check AST zero-float zero-ast.Div Python oracle & live Lean 4.36.0 negative tamper rejection + 35/35 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `FrontierSplit.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 11 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 69/69 declarations strictly within [propext, Classical.choice, Quot.sound] (8 strictly choice-free); Ubuntu CI #51446102956 passes lake build, leanchecker --fresh FrontierSplit & Solution, check_readme_axioms.py, 255-check AST zero-float zero-ast.Div Python oracle + live Lean tamper rejection (isotropic4Count 3 = 34), and 35/35 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA token CHECKSUMS.sha256.tsr (SHA-256 2d1ce2d1...) and Software Heritage save request #2797700 (swh:1:snp:4464d3532a36ccdff2c48e0f06b92b2bf224bc3a). Scope boundaries: 0/2,000 grand Mega-Atlas problems retired; Erdos Problem #142 ($10,000), quasipolynomial r_4(N) over Z, Rudin conjecture, optimal asymptotic container and biased-game constants, general non-abelian progression-free phase boundaries beyond subgroup transfer, and quantitative entropic inverse U^3/U^4 theorems over Z remain OPEN WORLDWIDE. Classical and contemporary authors credited explicitly: Erdos-Turan (1936), Behrend (1946), Shannon (1948), Loomis-Whitney (1949), Roth (1953), Varnavides (1959), Erdos-Selfridge (1973), Szemeredi (1975), Beck (1981), Kleitman-Winston (1982), Gowers (2001), Balogh-Morris-Samotij (2015), Saxton-Thomason (2015), Raghavan (2025), Krachun (2026), Sabatini (2026), Yang (2026), Moreira-Mudgal (2026), and Han (2026). Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-containers-beck-sabatini-supersat-and-entropic-u3 && sha256sum -c CHECKSUMS.sha256 && lake build FrontierSplit Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh FrontierSplit && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_frontier_split.py
```
