# Evidence & Falsification Dossier — `0TH-2026-106`

**Title:** Curvature-Sound DP1 Behrend Bounds, Zero-Mathlib Interval-Moment CRT Sarkozy Amplification, AG(3,p) Non-Isomorphism & Two-Apex Cones, and Sherali-Adams vs. Lasserre-1 Barriers  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-24)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals |
| Pinned Git Submodule | `repos/erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals` @ `416486b01fa50e87ffe1b598c9950ddb176c395f` |
| GitHub Release | https://github.com/0thernes/erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-106_erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals/Donahue_2026_DP1_Behrend_Sarkozy_CRT_AG3_SA_Duals.pdf` |
| Frozen PDF SHA-256 | `af28de7757672d12b6051483b1d202c7c9fa79394fb007f5ece3b85e05144517` |
| arXiv / Source Bundle SHA-256 | `1b3a247aa9621d0a3d319f32b3e37d3e5e23440b6c8bb7e087d9218c8cfb17de` |
| CI Verification Run | https://github.com/0thernes/erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals/actions/runs/51483708506 |
| Software Heritage SWHID | `swh:1:snp:54ad163debc3a234d1bb21f6c6f49bd1d1988022` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 four-pillar Wave-8 Sovereign Conquest Suite (10 Lean files, 6,279 lines, 162 proved theorems/lemmas, 384 declarations, 66/66 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 3 zero-axiom certificates, 9 non-vacuity & adversarial controls, Ubuntu CI #51483708506 SUCCESS, DigiCert RFC 3161 TSA fe4c8419, SWH swh:1:snp:54ad163debc3a234d1bb21f6c6f49bd1d1988022, 8-page 0-warning Tectonic AMS-LaTeX monograph) closing four targets surrounding Erdos Problem #142 (R365-R368): (1) M09 CROWN TAKEOVER (flips M09 SPLIT -> #1 OUTRIGHT): 453-knot curvature-sound DP1 sub-eigenvector certification (K=320, K_aux=640, 530x smaller than [Cir2026]'s 240,000-bin DP0) pure-kernel certifying lambda_cert = 5605769/10^7 => C_2 < 2.584595* < 2.584613* < C_2([Cir2026]) < 2.585685* ([SB2026]), plus exact QRat secant/trapezoidal curvature bounds, notch hyperbola dominance, convex rational drop-state potentials, and Behrend Euclidean-sphere 3-AP-free extraction; (2) M30 Zero-Mathlib Interval-Moment CRT Sarkozy Amplification Framework (lem:reverse through thm:criterion, pure-Nat Bernoulli exponential beats polynomial) + pure-kernel 6 Paley prime chains (3,7,11,31,59,103), 32-leaf depth-4 binary first-return dictionary (193 2-adic edges, alpha = 0.75336 > 0.7531 > 0.7528), and 9-component 0.7580765968129* rational budget surplus; (3) M17 universal all-odd-prime QNR product law & Redei projective triangle (3(p+1)/2), all-prime Single-Apex 2-Blocker & Two-Apex Disjoint Cone blocking theorems, pure-kernel proof that AG(3,7) Elliptic(8) (228 pts, min plane >= 26) and Torus(1,2,-1) (228 pts, z=0 plane = 18) are non-isomorphic under ALL of AGL(3,7), pure-kernel AG(3,11) = 1,020 (matching go6602), AG(3,13) = 1,744, and PG(2,13) 38-pt 2-fold blocking set (38 < 39, 1,740-pt cone); (4) B23 exact primal+dual SA_1, SA_2, Lasserre_1 on every 2-(N,k,lambda) design, universal numerator-1 gap 1/((k-1)(k^2-k+1)), sharp three-level separation Lasserre_1 < SA_2 < SA_1 iff N > k^2-k+1 (equality on Fano N=7, k=3; reversal at N=6), constant-density integrality-gap barrier, and all-prime p >= 5 F_p^2 (p-1)-AP strict gap.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 10 Lean files, 6,279 lines, 162 proved theorems/lemmas, 384 declarations, 66/66 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 3 zero-axiom certificates, Ubuntu CI #51483708506 SUCCESS passing lake build + independent leanchecker --fresh Wave8Crowns + scripts/audit_lean_suite.py & live Lean negative tamper rejection + AST zero-float zero-ast.Div Python oracle & brute-force AG(3,7/11/13) all-line replay + 34/34 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `Wave8Crowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms; VerifyAxioms.lean audits 66/66 declarations strictly within [propext, Classical.choice, Quot.sound] (3 zero-axiom certificates); Ubuntu CI #51483708506 passes lake build, independent leanchecker --fresh Wave8Crowns, audit_lean_suite.py (+ live negative Lean tamper rejection), AST zero-float zero-ast.Div Python oracle (brute-force checking all 2,793 + 16,093 + 30,927 AG(3,p) lines + 183 PG(2,13) lines + live tamper test), and 34/34 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA fe4c8419 and permanent Software Heritage snapshot swh:1:snp:54ad163debc3a234d1bb21f6c6f49bd1d1988022 (doi: null, no external DOI minted). Scope boundaries: Erdos Problem #142 ($10,000), the true asymptotic Behrend constant C_2, the Furstenberg-Sarkozy power-saving conjecture, higher-round SOS_r (r >= 2) tightness, and exact AG(3,p) maxima (p >= 7; go6602 holds AG(3,13)=1,752 > 1,744) remain OPEN WORLDWIDE. Continuum r_3(N) passage in Pillar 1 follows the published Elkin-Green-Wolf continuous-limit reduction; Pillar 2's 9-component theorem certifies exact rational budget surplus only. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals && sha256sum -c CHECKSUMS.sha256 && lake build && lake env leanchecker --fresh Wave8Crowns && python3 scripts/audit_lean_suite.py && python3 scripts/verify_wave8_crowns.py
```
