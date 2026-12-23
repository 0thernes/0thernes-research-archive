# Evidence & Falsification Dossier — `0TH-2026-081`

**Title:** Zero-Mathlib Lean 4.36.0 Formalization Across Thirteen Frontier Operations of Erdos Problem #142: Peluse PET U^3-Control, Pure-Kernel c_2(Z/7Z)=22, Golden-Ratio F_5^n Fourier Energy, Lovett Rank Separation, Step-3 BCH, Tier-7 Rankin Constants, and Pure-Integer Entropy  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-ops10-to-21-campaign-v67 |
| Pinned Git Submodule | `repos/erdos-142-ops10-to-21-campaign-v67` @ `deea5e2ec257bd6e37f303a9e0d27a0f8a2bcf98` |
| GitHub Release | https://github.com/0thernes/erdos-142-ops10-to-21-campaign-v67/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-081_erdos-142-ops10-to-21-campaign-v67/Donahue_2026_erdos142_ops10_to_21_campaign_v67.pdf` |
| Frozen PDF SHA-256 | `d4f2a478e262339403c3745a56a2d77df2c3a0247f42498e011a149616f3115e` |
| arXiv / Source Bundle SHA-256 | `a3dc4e0b5fae2cfdddaec3a33067419931ed6357069500e02176ad0338cc0191` |
| CI Verification Run | https://github.com/0thernes/erdos-142-ops10-to-21-campaign-v67/actions/runs/51218787591 |
| Software Heritage SWHID | `swh:1:rev:deea5e2ec257bd6e37f303a9e0d27a0f8a2bcf98` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization suite (15 files, 8,838 lines, 326 theorems/lemmas, 65/65 audited crown declarations strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across CampaignV66 & Solution, AST-audited zero-float zero-ast.Div Python oracle + live sorry tamper rejection, 9-page 0-warning AMS-LaTeX monograph) targeting thirteen frontier battle operations (OP-10 through OP-21): (1) All-slope all-order Generalized von Neumann over Z/NZ (gvn_general_slopes_all_m), Gowers 1998 U^3 4-AP and 2001 all-k U^{k-1} bounds, and unconditional U^3 4-AP deviation control; (2) Float-free golden-ratio Z[tau] Fourier engine over F_5^n proving Parseval, fourth-moment = U^2, Gowers 1998 Prop 5.3 U^3-energy inequality (gowers_1998_prop53_u3_energy_f5), odd-prime quadratic integration, exact 2dR quadratic-rank regularization, and non-vacuous M03 REDUCTION_ONLY bridge; (3) Sharp all-k zero-wrap embedding P>=2N-1 (counterexample P=2N-2), two-sided Bourgain regular Bohr shells, 3-step nilpotency and exact integer-scaled Step-3 BCH in UT_4(Z), and Leibman fourth-derivative vanishing; (4) Lovett (2019) order-3 tensor rank inequality p^{2n}<=Z(T)p^{r1+r2+r3} over all (Z/pZ)^n, explicit infinite family proving strict separation arank<2=prank for every p>=2, symmetric cubic polarization, and single-atom conditioned cubic rank avoiding exponential d_3 cascade; (5) Pure-kernel rational atanh Tier-7 Rankin constants across all 64 lengths k=65..128 (C_k<29.602331, C_128<26.811531, -47.14% vs O'Bryant), universal all-p>=2 separable convex dM^2 curvature lock, and exact rational dyadic Abel convergence sum_{j=1}^K 1/j^2 <= 2-1/K vs harmonic divergence H(2^m) >= 1+m/2; (6) Pure-kernel exact c_2(Z/7Z)=22 via 22-pt witness + proved-sound 321-node incremental domain-propagation B&B across all 3 Aff(F_7) orbits (zero native_decide), c_3(Z/4Z)>=41, exact c_3(Z/2Z)=6, all-dimension box-norm square^d Cauchy-Schwarz, Ajtai-Szemeredi d-corner projection, and 4-player NOF communication lower bound N^3<=2^c M; (7) Pure-integer (zero-logarithm) Shannon mutual information I(X;Y)>=0, strong subadditivity I(X;Y|Z)>=0, GGMT sumset-entropy fibring, Z-Freiman doubling chain, Peluse (2019, Duke Math. J.) quantitative PET U^3-control over every prime p>=5 (peluse_2019_annals_pet_u3_control_fp), and all-order Gowers self-dual pairing, phase gauge invariance, and ut_4(Z) Jacobi identity.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 15 Lean files, 8,838 lines, 326 theorems/lemmas, 65/65 audited crown theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh exit 0 across CampaignV66 & Solution)
- **Library Entry Point:** `CampaignV66.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 15 Lean files compile cleanly in Lean 4.36.0 with zero Mathlib, zero sorry, zero admit, zero native_decide, autoImplicit=false, warningAsError=true, pass VerifyAxioms.lean (65/65 strictly in [propext, Classical.choice, Quot.sound]) and independent Ubuntu leanchecker --fresh across CampaignV66 & Solution (CI #51218787591), and pass AST-audited zero-float zero-ast.Div Python cross-checks plus live sorry tamper rejection. Conditional M03 and M04 density-increment bridges are explicitly tagged REDUCTION_ONLY. Erdos Problem #142 ($10K), Erdos #3, Rankin's asymptotic exponent 1/ceil(log2 k), non-Ackermann 3D corner upper bounds (S1), torsion-free Z-PFR (S2), quasipolynomial r_4(F_5^n)/r_5(F_7^n), and polynomial U^{s+1} inverse theorems remain OPEN worldwide. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-ops10-to-21-campaign-v67 && sha256sum -c CHECKSUMS.sha256 && lake build && lake env leanchecker --fresh CampaignV66 && lake env leanchecker --fresh Solution && python3 scripts/verify_campaign_v67.py --with-lean
```
