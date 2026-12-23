# Evidence & Falsification Dossier — `0TH-2026-096`

**Title:** Zero-Mathlib Lean 4 Formalization of Sanders's Quasipolynomial Bogolyubov-Ruzsa, Bonami-Beckner Hypercontractivity & KKL, Mann-Lindstrom-Dirac Additive Extremals, Cyclic B2[2] Phase Dips, and Off-Diagonal 3-AP Overtake  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals |
| Pinned Git Submodule | `repos/erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals` @ `9df8ee7a761013b2d71b45feca3956e37f83f593` |
| GitHub Release | https://github.com/0thernes/erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-096_erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals/Donahue_2026_Sanders_Bogolyubov_Bonami_Mann_Sidon.pdf` |
| Frozen PDF SHA-256 | `407d9d80f29e18933cb811784b0816b99c4a64f9a9c0a9409c6d0f73e2f1baee` |
| arXiv / Source Bundle SHA-256 | `942148fd5811d381ec459bb95240d011988a5cf3959dac8b773975a3b03f8ec6` |
| CI Verification Run | https://github.com/0thernes/erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals/actions/runs/51365139520 |
| Software Heritage SWHID | `swh:1:snp:d33c16c009d65830eaf457755e0fcc4def2e735a` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (10 Lean files, 10,860 lines, 360 declarations, 57/57 audited flagship & control declarations strictly within [propext, Classical.choice, Quot.sound], Ubuntu CI #51365139520 GREEN passing sha256sum -c CHECKSUMS.sha256, lake build, leanchecker --fresh, 57/57 axiom audit, and AST zero-float zero-ast.Div 90-check Python oracle + live Lean kernel tamper rejection, 9-page 0-warning 0-overfull AMS-LaTeX monograph) across four sovereign zero-overlap pillars surrounding Erdos Problem #142: (1) all-r even Khintchine-Rudin moments, Chang's spectral structure theorem on F_2^n, Croot-Sisask L^{2p} almost-periodicity, Tom Sanders's (2012) quasipolynomial Bogolyubov-Ruzsa theorem (4A contains a subspace of codimension O((log(2/alpha))^4)), classical Bogolyubov quadratic codimension bound, and zero-axiom separation sanders_beats_classical_bogolyubov_at_R20 (Sanders beats classical Bogolyubov from R = 20); (2) exact Bonami-Beckner (4,2) and dual (4/3,2) hypercontractivity on {-1,+1}^n, degree-d L^4/L^2 bounds, hypercube small-set expansion, level-k Fourier weight bounds, Poincare inequality, and Kahn-Kalai-Linial (1988) max-influence theorem; (3) Henry Mann's (1942) finite-prefix theorem, Schnirelmann density & choice-free cover when alpha+beta >= 1, Bernt Lindstrom's (1969) fourth-root Sidon bound, choice-free Erdos-Turan (1941) parabola Sidon sets for all odd primes, choice-free all-h B_h upper bound, and G. A. Dirac's (1951) additive-basis non-constancy theorem; and (4) universal k-uniform and 3-AP hypergeometric supersaturation amplification, exact cyclic B_2[2] on Z/NZ table for N=5..13 proving the non-monotonic phase dip 7->6->7 at N=11->12->13 via even-modulus 2-torsion doubling collision, pure-kernel integer/cyclic 3-AP supersaturation shockwaves (14x amplification), zero-Mathlib prime Cauchy-Davenport on Z/pZ, and all-odd-prime off-diagonal 3-AP sharp bounds with exact phase overtake over symmetric 3-AP sets at p=13, together with eight sharp negative controls and non-vacuity witnesses.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 10 Lean files [8 proof + Challenge.lean + VerifyAxioms.lean], 10,860 lines, 360 declarations, 57/57 audited flagship & control declarations strictly within [propext, Classical.choice, Quot.sound] with schnirelmann_cover_when_sum_ge_one, erdos_turan_parabola_sidon_all_odd_primes, bh_set_upper_bound, dirac_no_constant_ordered_rep, control_pillar1_hyperplane_nonvacuous, and control_pillar3_dirac_requires_c_pos strictly choice-free [propext, Quot.sound], control_pillar2_bonami_and_poincare_tightness strictly [propext], and sanders_beats_classical_bogolyubov_at_R20, control_pillar3_mann_requires_zero_membership, and control_pillar4_cauchy_davenport_fails_at_4 using 0 axioms, Ubuntu CI #51365139520 SUCCESS passing sha256sum -c CHECKSUMS.sha256 + lake build + leanchecker --fresh on SandersFrontier & Solution + 57/57 axiom audit + AST zero-float zero-ast.Div Python oracle & live Lean tamper rejection)
- **Library Entry Point:** `SandersFrontier.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 10 Lean files compile cleanly in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, 0 floats; VerifyAxioms.lean audits 57/57 flagship & control declarations strictly within [propext, Classical.choice, Quot.sound] (6 declarations strictly choice-free [propext, Quot.sound], 1 strictly [propext], 3 using 0 axioms); Ubuntu CI #51365139520 passes sha256sum -c CHECKSUMS.sha256, lake build, leanchecker --fresh on SandersFrontier & Solution, 57/57 axiom audit, and AST zero-float zero-ast.Div 90-check Python oracle with live Lean kernel tamper rejection; Software Heritage minted permanent snapshot swh:1:snp:d33c16c009d65830eaf457755e0fcc4def2e735a. Classical authors credited explicitly: Khintchine (1923), Rudin (1960), Chang (2002), Croot-Sisask (2010), Sanders (2012), Bonami (1970), Beckner (1975), Kahn-Kalai-Linial (1988), Schnirelmann (1933), Mann (1942), Erdos-Turan (1941), Lindstrom (1969), Dirac (1951), Cauchy (1813), Davenport (1935), Varnavides (1959), and Kelley-Meka (2023). Erdos Problem #142 ($10,000), Kelley-Meka/Bloom-Sisask analytic iteration over Z, asymptotic B_2[2] on Z/NZ for large N, off-diagonal k-AP bounds for k >= 4, and external peer review remain OPEN WORLDWIDE. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals && sha256sum -c CHECKSUMS.sha256 && lake build SandersFrontier Challenge Solution && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh SandersFrontier && lake env leanchecker --fresh Solution && python3 scripts/verify_sanders_frontier.py --tamper-test
```
