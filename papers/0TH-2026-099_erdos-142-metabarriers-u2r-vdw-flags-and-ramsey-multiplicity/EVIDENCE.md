# Evidence & Falsification Dossier — `0TH-2026-099`

**Title:** Erdos #142 Structural Meta-Barriers, Spectral-Positivity-Free U^{2,2r}/U^{3,2r} Sifting, Diagonal Mixed van der Waerden Primality Boundaries, Additive Flag-SOS Multiplicity Disproofs, Odd-k=5 Quartic-Norm Separation, and Rudin Squares-in-AP Energy in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity |
| Pinned Git Submodule | `repos/erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity` @ `56e84e3b6acae399a99a593c9523603d757bb9d4` |
| GitHub Release | https://github.com/0thernes/erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-099_erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity/Donahue_2026_metabarriers_u2r_vdw_flags_and_ramsey_multiplicity.pdf` |
| Frozen PDF SHA-256 | `28c258c070c80f2222912c16452b1822d78c523bb47892994955df14732657d9` |
| arXiv / Source Bundle SHA-256 | `fe41baa573e5637a25a8b66aef533a991b52602c8357bd3397b47a9febb6ddb5` |
| CI Verification Run | https://github.com/0thernes/erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity/actions/runs/51417088630 |
| Software Heritage SWHID | `swh:1:snp:42846eda3ef5216e40aeee23d53433af503aeda9` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (12 Lean files, 9,008 lines, 264 theorems, 405 total declarations, 85/85 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 35/85 strictly choice-free and 5/85 zero-axiom, 15 Palomar Challenge/Solution targets, 10 non-vacuity and adversarial negative controls, Ubuntu CI #51417088630 GREEN passing lake build, 85/85 VerifyAxioms.lean audit, README axiom parity, leanchecker --fresh MetaFrontier & Solution, AST zero-float zero-ast.Div 385-check Python oracle + live Lean kernel tamper rejection, and 22/22 sha256sum -c CHECKSUMS.sha256, DigiCert RFC 3161 TSA 14959de5, 14-page 0-warning 0.00-pt AMS-LaTeX monograph) across five frontiers surrounding Erdos Problem #142 (R322-R326): (1) Fekete-subadditive product-supermultiplicative [1/6, 1/2] Raghavan-Behrend exponent-oscillation barrier, [4/5, 1] fixed-exponent constant-oscillation barrier, choice-free Faulhaber unamortized rank wall locking Sanders rank-4 at c*L_0^6 <= 6*D_0 with amortized O(L_0) necessity for Behrend 1/2, multiplicative scale collapse, and constructive finite-scale Guerra-Toninelli rate; (2) spectral-positivity-free zero-Fourier physical-space Kelley-Meka U^{2,2r} 3-AP sifting over every odd Z/NZ and all r >= 1 (Leng-Milicevic arXiv:2612.23392), NEW higher-order weighted-fiber U^{3,2r} 4-AP sifting over every Z/NZ with gcd(6,N)=1 via zero-division nat_weighted_holder, and choice-free Yao Zhi (arXiv:2612.25515) weighted-collision CS, all-rational fractional-energy log-convexity, and popular-sum core truncation; (3) exact r_k-complement bridge W(k)=min{n : r_k(n) <= n-k}, NEW complete biconditional primality characterization W(k)=k(k-1)+1 <-> IsPrime(k) for ALL k >= 2 via Monotone-Jump Classification, NEW universal shift-2 composite lower bound W(k) >= (k-1)p+3 for all k >= p+1, NEW k=10 prime-gap jump disproof W(10) >= 69 > 66 via [10,19,24,29,38,46,47,51,60], and pure-kernel exact W(2..6)=3,7,12,21,28; (4) exact 2-color 3-AP (odd N), Schur (all N >= 1), and 4-AP (gcd(6,N)=1) flag identities, universal periodic lift M_k(BM,A)=M^2 M_k(B,A), NEW all-M infinite disproofs of 2-color 4-AP commonality (1/11 < 1/8 on Z/11MZ) and 3-color 3-AP commonality (25/361 < 1/9 on Z/19MZ, per-color 13,6,6), NEW exact 3-color monochromatic-rainbow SOS conservation law 2*M_3^mono = R_3^rainbow + sum(|C_i|-|C_j|)^2, and reusable FlagPSDCert rational SOS verifier; and (5) odd-k=5 anisotropic quartic-norm variety A_5(p,m) subset F_p^(3m+4) (p = 1 mod 4) with closed-form |A_5(p,m)| = p^(3m+3) - (p^3-1)p^m(2p-1)^m, 4th-difference d_u=0 collapse, single-coordinate degenerate bounds (<= 2p^3, <= 2p^5), t-fold alpha^8 scaling, >50x separation at (5,12), pure-kernel oracle at (5,1) (10,045 / 11,785), and Cushman-Glidewell (arXiv:2612.27034) Rudin squares-in-AP energy-divisor bottleneck |A|^2 <= (2N-1)(M+1) with witnesses Q(3)>=3, Q(6)>=4, Q(8)>=5 (E=57).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 12 Lean files, 9,008 lines, 264 theorems, 405 declarations, 85/85 audited headline, control & Solution declarations strictly within [propext, Classical.choice, Quot.sound] with 35/85 strictly choice-free and 5/85 zero-axiom, Ubuntu CI #51417088630 SUCCESS passing lake build + 85/85 VerifyAxioms audit + README axiom parity + independent leanchecker --fresh MetaFrontier & Solution + 385-check AST zero-float zero-ast.Div Python oracle & live Lean 4.36.0 negative tamper rejection + 22/22 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `MetaFrontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 12 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats, 0 custom axioms, 0 heartbeat/recursion overrides; VerifyAxioms.lean audits 85/85 declarations strictly within [propext, Classical.choice, Quot.sound] (35/85 strictly choice-free, 5/85 zero-axiom); Ubuntu CI #51417088630 passes lake build, 85/85 VerifyAxioms audit, README axiom parity, independent leanchecker --fresh MetaFrontier & Solution, 385-check AST zero-float zero-ast.Div Python oracle + live Lean kernel tamper rejection, and 22/22 sha256sum -c CHECKSUMS.sha256; DigiCert RFC 3161 TSA token CHECKSUMS.sha256.tsr (SHA-256 14959de5...) and Software Heritage permanent snapshot swh:1:snp:42846eda3ef5216e40aeee23d53433af503aeda9. Prior archive entries 0TH-2026-092 (R281) and 0TH-2026-098 (R317-R321) are credited explicitly for overlapping foundational motifs (N_4 anisotropy, parallel B_5(p,m) variety, Fekete/rank-loss and Goodman/Rosa baselines); in Pillar 5, the symbolic m-dimensional Gaussian non-degenerate fiber assembly is proved analytically in the monograph and certified concretely at (5,1) rather than as a single symbolic finite-list sum over F_p^(6m+4). Classical and 2026 authors credited explicitly: Fekete (1923), Erdos-Turan (1936), Behrend (1946), Roth (1953), Goodman (1959), Rudin (1960), Szemeredi (1975), Bombieri-Granville-Pintz (1992), Gowers (1998, 2001), Guerra-Toninelli (2003), Razborov (2007), Brown-Landman-Robertson (2008), Wolf (2010), Sanders (2011, 2012), Kelley-Meka (2023), Bloom-Sisask (2023), Leng-Sah-Sawhney (2024), Elvin et al. (2026), Raghavan (2026), Leng-Milicevic (2026), Yao Zhi (2026), and Cushman-Glidewell (2026). Erdos Problem #142 ($10,000), Rudin's Conjecture, quasipolynomial r_4(N), general composite mixed VdW thresholds, optimal 4-AP / 3-color 3-AP Ramsey multiplicity constants, and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity && sha256sum -c CHECKSUMS.sha256 && lake build MetaFrontier Challenge Solution VerifyAxioms && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh MetaFrontier && lake env leanchecker --fresh Solution && python3 scripts/verify_meta_frontier.py --tamper-test
```
