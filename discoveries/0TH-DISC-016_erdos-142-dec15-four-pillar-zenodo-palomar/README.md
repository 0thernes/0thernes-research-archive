# 0TH-DISC-016 — Erdős Problem #142 Four-Pillar Standalone Live Releases (Zenodo DOIs, SWHIDs & Live Palomar Mechanical Verification)

- **Author:** Alexander Stephen Donahue (ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **Date:** 2026-12-15
- **Status:** Not externally peer reviewed; AI-assisted formalization disclosed; Erdős Problems #142 and #160 remain **OPEN**.

## Live Published Repositories & Persistent Identifiers

| Pillar | GitHub Repository (`main` HEAD) | Zenodo Version DOI (Concept DOI) | Software Heritage SWHID | Live Palomar Status |
| :--- | :--- | :--- | :--- | :--- |
| **Pillar 1** | [`0thernes/erdos142-nilpotent-slice-rank-eg`](https://github.com/0thernes/erdos142-nilpotent-slice-rank-eg) @ `79f7a83d` | [`10.5281/zenodo.25225153`](https://doi.org/10.5281/zenodo.25225153) (`25225152`) | `swh:1:snp:c9d0199bcbda76066efb3b734ce042935ded7567` | `v0.4` schema PASS; queued pending `submit.palomar-registry.org` HTTP 503 recovery |
| **Pillar 2** | [`0thernes/erdos142-torus-reducibility-v3`](https://github.com/0thernes/erdos142-torus-reducibility-v3) @ `a41a44c8` | [`10.5281/zenodo.25225162`](https://doi.org/10.5281/zenodo.25225162) (`25225161`) | `swh:1:snp:62f906f105f671afdfaaaef22cc61470deb223f9` | **PASSED live mechanical verification** (`lgk2pxngbagk`, `PalomarSubmission` run `49481527162` `#7011`, `lake comparator` `1m 23s` GREEN) |
| **Pillar 3** | [`0thernes/erdos142-subquarter-ghost-erdos160`](https://github.com/0thernes/erdos142-subquarter-ghost-erdos160) @ `0977b062` | [`10.5281/zenodo.25225171`](https://doi.org/10.5281/zenodo.25225171) (`25225170`) | `swh:1:snp:12029ed80bf1e06bdf171c06baf83ae3a7b0cdc8` | `v0.4` schema PASS; queued pending `submit.palomar-registry.org` HTTP 503 recovery |
| **Pillar 4** | [`0thernes/erdos142-sherali-adams-hierarchy`](https://github.com/0thernes/erdos142-sherali-adams-hierarchy) @ `b4fe40ba` | [`10.5281/zenodo.25225189`](https://doi.org/10.5281/zenodo.25225189) (`25225188`) | `swh:1:snp:1c504cb94b704f21389b7f7863ca70778e4a46e6` | `v0.4` schema PASS; queued pending `submit.palomar-registry.org` HTTP 503 recovery |

## Verification Boundaries

- All 31 Palomar-isolated headline theorems across Pillars 1–4 compile in zero-Mathlib Lean 4.35.0 with zero `sorry`, zero `admit`, zero `native_decide`, zero `bv_decide`, and zero custom axioms, and pass 5/5 operational independent Lean kernels (`lean`, `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche --verified`, `con-ron --verified`, `nanoda_bin`; bundled `lean4lean` returns `incompatible header` on Lean 4.35.0 `module` `.olean` files and is recorded as N/A).
- Pillar 2 global reduction (`NoLine27 ∧ NoPlane76 → M((Z/9Z)^3) ≤ 222 ∧ v_3 ≤ 74/243`) is 100% Lean-kernel verified (including live Palomar `lake comparator` run `49481527162`), while `NoLine27` and `NoPlane76` are certified externally by dual independent C++20 verifiers (`251,666,838` $K_4$ tuples across 7 orbits $	o 0$ hits in `30.7s` + zero-symmetry brute-force audit `EXIT 0`).
- Pillar 3's Rankin $k = 17$ lower bound and Hardy Exp-Log anti-lookup barrier are unconditional; its `[3, 16]` collapse and Erdős #160 lifts are parametric over any subquarter Roth bound (independently verified locally via `c0ldzy17/roth-subquarter` `221/221` `LeanChecker.replayFromImports` pass).
