# Evidence & Falsification Dossier — `0TH-2026-118`

**Title:** All-k D-Flow Potential Duals, Chromatic-Rainbow Bridges, Multipartite Cap Sets, Sarkozy 4b Composite DAGs, and All-k Saturation Coupling: A Zero-Mathlib Lean 4.36.0 Verification Suite  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns |
| Pinned Git Submodule | `repos/erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns` @ `3821845f1de63db338a71aac6cb9fd55a69e7c7f` |
| GitHub Release | https://github.com/0thernes/erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-118_erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns/Donahue_2026_erdos142_dflow_chromatic_rainbow_capset_sarkozy.pdf` |
| Frozen PDF SHA-256 | `cdb1ea7c03b1390116f4af0d7efae72b8ff4847b7e563def49d5269a86b30eba` |
| arXiv / Source Bundle SHA-256 | `de98d83cf56c077a8dc51ba75fc3645dcbfef3c789ee56aaef0c04fdc0d3f37a` |
| CI Verification Run | https://github.com/0thernes/erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns/actions/runs/51985138743 |
| Software Heritage SWHID | `swh:1:snp:3a14184b00c244f83e6ca6c4eab4d174e169ca06` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 five-pillar verification suite (Ubuntu CI #51985138743 SUCCESS, leanchecker --fresh PASS, SWHID swh:1:snp:3a14184b00c244f83e6ca6c4eab4d174e169ca06, DigiCert RFC 3161 TSA granted, 5-page 0-warning Tectonic AMS-LaTeX PDF + clean-room arXiv tarball) proving: (1) universal all-k D-flow periodic averaging, tight D-zero gap-padding, k/(k-1) sandwich & dyadic-sum equivalence (strictly [propext, Quot.sound]), Bellman-Ford potential dual soundness, 11 exact pure-kernel beta_k(D) closures (beta_3(1..2)=2/3, beta_3(3)=1/2, 5-step plateau beta_3(4..8)=4/9, beta_4(1)=3/4, beta_4(2..3)=2/3), extended lower witnesses beta_3(10)>=4/11 & beta_3(26)>=8/27, and cleared-integer orbit/alteration gates; (2) VdW-chromatic Galois duality, constructive zero-randomness Lovasz-Stein shift-covering upper bound, sharp unconditional 2/3-fraction Erdos #160 -> r_3(N) bridge (2N <= 3C*r_3(N)), strict #160 vs chi_3 separation on [0,8), cyclic product lift, and pure-kernel W(3;1)=3, W(3;2)=9, W(3;3)>=27, W(4;2)>=35; (3) general r-part cap-set hypergraph blowup with r=4 outer codes generating the exact 20-cap in F_3^4 and strict 96-cap in F_3^6 (96^2=9216 > 8000=20^3), zero-Mathlib Collatz-Wielandt Perron transfer, all-dim non-separable strictly midpoint-convex Behrend engine, exact EHPS 2-band global AM-GM ceiling + A(49/80)=6959/23520, and a sharp carry-rigidity dichotomy (every 2-digit base-M l2^2 shell is unconditionally 3-AP-free for all M>=2 even with carries vs 4-digit base-2 counterexample (3,6,9) with zero axioms); (4) all-odd-prime cyclotomic Gauss-sum norm-squared |G(a,p)|^2=p (zero complex numbers), Fejer PSD & Parseval energy, universal CRT rank-sum DAG product & reversed-rank square-difference-free integer lift, all-digit squarefree layer lift, and 4 pure-kernel 3-prime Sarkozy composite DAGs at M in {105,165,231,385} led by M=231 (|S|=24, H=7, local exp 0.791848); (5) Erdos #142 existential spec-vacuity & asymptotic exclusion barriers, universal k-independent saturation-supersaturation coupling N-|A| <= C(|A|,2) + 2*#AP_{k-1}(A) and 2N+|A| <= 3|A|^2 (for all k>=3), and pure-kernel 5-AP saturation ladder s_5(5..10)=(4,4,5,6,6,7) with maximal witnesses through N=15.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 6 core/pillar Lean modules + FrontierCrowns/Challenge/Solution/VerifyAxioms, 43/43 audited declarations strictly within [propext, Classical.choice, Quot.sound] with 22 strictly choice-free [propext, Quot.sound] and 1 zero-axiom, zero sorry, zero admit, zero native_decide, Ubuntu CI #51985138743 SUCCESS passing lake build + leanchecker --fresh FrontierCrowns & Solution + VerifyAxioms diff + check_readme_axioms.py + AST zero-float Python oracle with live Lean tamper rejection + 29/29 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `FrontierCrowns.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, zero sorry, zero admit, zero native_decide, 43/43 audited theorems strictly within [propext, Classical.choice, Quot.sound] with 22 choice-free and 1 zero-axiom) with Ubuntu CI #51985138743 SUCCESS, independent leanchecker --fresh PASS, AST zero-float Python oracle + live Lean kernel tamper rejection, DigiCert RFC 3161 TSA, and permanent Software Heritage snapshot swh:1:snp:3a14184b00c244f83e6ca6c4eab4d174e169ca06 (doi: null). Scope boundaries: Erdos Problem #142 (,000), Erdos #3, Erdos #160, and asymptotic 4a/4b/4c optimality remain OPEN WORLDWIDE (0/2,000 grand Mega-Atlas problems retired); for s_5(11..15), Lean proves maximal upper witnesses while exact minimality is verified by the exhaustive zero-float Python oracle. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns && sha256sum -c CHECKSUMS.sha256 && lake build FrontierCrowns Challenge Solution VerifyAxioms && lake env leanchecker --fresh FrontierCrowns && lake env leanchecker --fresh Solution && python3 scripts/check_readme_axioms.py && python3 scripts/verify_frontier_crowns.py --tamper-lean
```
