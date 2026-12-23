# Evidence & Falsification Dossier — `0TH-2026-075`

**Title:** The Pauli Contextuality Atlas (v6.0.0): Exhaustive W(3,2) Quartic Closure, 2^60 Frembs Constancy, Pure-Kernel GAP-02 MET-SDP, Five-Front Frontier Expansion, and 38 Zero-Mathlib Lean 4 Theorems  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Quantum Contextuality / Finite Symplectic Geometry / Formal Verification  
**Version / Date:** `v6.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/pauli-contextuality-atlas |
| Pinned Git Submodule | `repos/pauli-contextuality-atlas` @ `fdb57b352069528d6266c45a5b4f28d4e47d62db` |
| GitHub Release | https://github.com/0thernes/pauli-contextuality-atlas/releases/tag/v6.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-075_pauli-contextuality-atlas/main.pdf` |
| Frozen PDF SHA-256 | `df09e279f939717c035e4d6a98b4426923fad40ca00f7a47a8108ff12c661505` |
| arXiv / Source Bundle SHA-256 | `cc721400da74320a5e84ddb928b94ddcf5e3e6e03094370481ccbac9d392fd23` |
| CI Verification Run | https://github.com/0thernes/pauli-contextuality-atlas/actions/runs/51392655585 |
| Software Heritage SWHID | `swh:1:snp:4c96d3e3d9a3621d419725a042d102cdf23e4d61` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Unified Pauli contextuality Atlas v6.0.0 (120 grounded findings across 10 classes x 12 items, 204 domain incidences, 77 multi-domain, 55 primary references, 12 audited correspondence threads, 9 verified 0thernes quantum repos, 82-row N=2..21 ladder, 8 Escalation Towers, 25 Cross-Domain Bridges, 110x159 directed knowledge graph, zero-CDN WCAG 2.2 AA Observatory, 0-warning 10-page AMS-LaTeX monograph) paired with 38 zero-Mathlib Lean 4.35.0 theorems across 28 library modules independently verified by Ubuntu leanchecker --fresh Solution (CI #51392655585): (1) Thms 1-30 (v1.0.0-v4.0.0 retained): PRB-03 D_4-triality 960+960 spreads, PRB-01 D(45)-elimination & IIIY flip 1,358, GAP-02 Kramers-28 & PRB-02 Kramers-120, BRG-01 H^1 parity-circuit duality, Two-Spread d=1 all N>=2, 6Q double-hexagon d=0, GAP-08 2*sqrt(2) SOS, Point-Deletion Tower N=2..5, N=5..21 improved lower bounds & Infinite All-Even-N Exponential Kramers Separation (forall m>=4), PRB-08 all-N doily spectrum & linear odd-parity, PRB-06 skew H(2) 24-grid dichotomy & 6Q 35,847-line collapse, Tr(A B^2) tangent-cubic complements (1,184/5,075/22,298), and Steane (4,7) real-solid; (2) Thms 31-35 (v5.0.0 Five-Front Expansion): exact all-N Quartic-Variance Identity & Universal Section-Square Master Cancellation (diff=0) with integer-variance lifts on W(7,2) (1,451->1,452) and W(9,2) (28,786->28,787) plus Magic-Ratio-17 -3 family; Catalan/Mihailescu all-N Hoggar (N=3) & real Pauli-flat psi_16 (N=4) uniqueness + closed-form GL(N,2) tower; Quantum Catalytic Space (BQCL subseteq DQC1) <-> Pauli Contextuality bridge (720-split Sp(4,2) 1+1 monotonicity vs 1+2 Gaussian-integer break 112/15->113/15, catalytic T-count >=3, >=4, DQC1=3 collapse); 3D KS Minimality Wall (Cabello 33/14 13-basis load-bearing core, Conway-Kochen 31 formal tree uncolorability, Peres 33, Hoffman-Singleton integer rank-3 PSD SOS 3*750 < 2,500); and Frembs 192-ovoid Cameron-Liebler classification + SI-C visibility wall shattering (3/5->7/17->0.3367-><1/500); (3) Thms 36-38 (v6.0.0 Exhaustive Closures & GAP-02): universal discrete Hamburger ceiling 36*beta^2 <= m(mu_4 - m^2) and unconditional exhaustive kernel verification of all 32,768 W(3,2) valuations (2,048 gauge orbits) proving max Tr(A_f^4)/4 = 477 < 525 (closing d(W(3,2))=3 directly from Okumura's 2) + Z[sqrt(3)] polynomial (t^2-6t-3)(t+3)^2 + conditional N=3..5 lifts; sound 6-sharded unit-propagation DFS over all 2^60 Boolean functions on Stab_2 proving exact necessity (w=1:0, w=2:192, w=3:0) plus unconditional 2-case n=3 constancy (w in {0,8} via 9>7 & 315>135, eliminating all canonical and non-canonical w=4 supports) and all-n>=3 global constancy; and GAP-02 closure (d(E'_{0,1,2})=252) via universal 56x56 Gershgorin-Cholesky + frustrated-triangle soundness, zero-carry Kronecker base-2^45 dot-product equivalence, pure-kernel verification of all 10/10 hard MET-SDP certificates (968 masks at SCALE=256), and standalone zero-float verification of all 18,240/18,240 matrices across all 19 W(5,2) orbits (n<=89).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.35.0 (zero Mathlib, autoImplicit = false, zero sorry, zero native_decide, zero maxRecDepth overrides, Ubuntu lake env leanchecker --fresh Solution exit 0 + live negative tamper rejection)
- **Library Entry Point:** `lean/Solution.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 38 exported theorems in lean/Solution.lean pass Lean 4.35.0 lake build (zero Mathlib, zero sorry, zero native_decide), VerifyAxioms.lean (strictly within [propext, Classical.choice, Quot.sound], with Thm 23 depending on zero axioms [], Thms 6, 9, 27, 30 strictly [propext], Thm 1 strictly [Quot.sound], and Thms 4, 12, 15, 22 strictly [propext, Quot.sound]), Ubuntu leanchecker --fresh Solution (exit 0), live negative tamper gate, sha256sum --strict -c CHECKSUMS.sha256 (69/69), and all 14 exact Python solvers in CI #51392655585. Discrete algebraic identities, cleared-denominator inequalities, finite witness/census audits, KS tree soundness, rank-d PSD dimension-witness, catalytic T-count, quartic-variance, Hoggar uniqueness, discrete Hamburger ceiling, exhaustive 32,768-state W(3,2) quartic bound, 2^60 Frembs DFS soundness, and 56x56 Kronecker-Cholesky 10/10 MET-SDP soundness/certificates are checked inside Lean 4; standard Hermitian spectral-trace, Gram-matrix, Cauchy-Schwarz, Pauli 1-norm multiplicativity reductions, the 17,272 degree-shift E'_{0,1,2} matrices (verify_eprime_18240_exact.py), and the external 19-orbit W(5,2) orbit completeness are proved analytically and checked in zero-float Python arithmetic. Remaining open frontier brackets: L_9Q(O) in [1,260, 1,358] (PRB-01), Q-(9,2) in [6,512, 7,087] (PRB-02), Q+(9,2)\Q(8,2) in [5,075, 5,400] (PRB-04), Q-(9,2) deletion triad (PRB-11), Q+(9,2)\{p} in [6,930, 6,932] (PRB-12), W(7,2)\Q-(7,2) in [1,184, 1,260], and 3D KS [24, 31]. Retires 0/2,000 grand Mega-Atlas problems. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/pauli-contextuality-atlas && sha256sum --strict -c CHECKSUMS.sha256 && python3 solvers/verify_atlas_integrity.py && python3 solvers/prove_v5_five_front_breakthroughs.py && python3 solvers/test_quartic_moment_hoggar.py && python3 solvers/verify_frembs_frame_functions.py && python3 solvers/verify_eprime_18240_exact.py && cd lean && lake build PauliContextualityAtlas.SpreadSplitsBase && lake build PauliContextualityAtlas.SpreadSplitsLatin && lake build PauliContextualityAtlas.SpreadSplitsGreek && lake build PauliContextualityAtlas.QuarticMomentHoggar && lake build PauliContextualityAtlas.FrembsFrameFunctions && lake build PauliContextualityAtlas.NonadEPrimeCertsData && lake build PauliContextualityAtlas.NonadEPrimeCerts && lake build && lake env lean VerifyAxioms.lean && lake env leanchecker --fresh Solution
```
