# 0TH-DISC-017 — Erdős Problem #142 (Dec 15, 2026): Five Sealed Zero-Mathlib Lean 4.35.0 Pure-Kernel Suites (Points 26, 35, 37, Post-Szekeres Echo & Pellegrino Cap Bridge)

- **Author:** Alexander Stephen Donahue (ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **Date:** 2026-12-15
- **Canonical Repositories & Annotated Release Tags:**
  - [`0thernes/erdos-142-atlas`](https://github.com/0thernes/erdos-142-atlas) @ `f0ab686703220067b584bcf24cba317545d3fd42` · tag **`v0.27.0`**
  - [`0thernes/erdos-142-frontier-dossier`](https://github.com/0thernes/erdos-142-frontier-dossier) @ `2a5940823296d92ea611b0e8f6a508f7e348333d` · tag **`v2.7.0`**
  - [`0thernes/erdos-142-state-of-the-frontier`](https://github.com/0thernes/erdos-142-state-of-the-frontier) @ `1d8dea6122932edf17fc894927bc95086c8d804f` · tag **`v1.4.0`**
  - [`0thernes/erdos-142-ten-frontiers`](https://github.com/0thernes/erdos-142-ten-frontiers) @ `003ef670340d583c5a84f10423af4bce673b2bb9` · tag **`v1.1.0`**
- **Status:** Not externally peer reviewed; AI-assisted formalization disclosed; Erdős Problem #142 remains **OPEN**.

## Five Sealed Zero-Mathlib Lean 4.35.0 Pure-Kernel Suites

| # | Suite (`atlas/lab/` & `dossier/lab/`) | Core Mathematical Result | Axioms & Fresh Kernel Check |
| :--- | :--- | :--- | :--- |
| **1** | `slice_rank_torus_decay` (Dossier Point 35) | Zero-Mathlib Ellenberg–Gijswijt slice-rank cap-set bound + universal all-$d$ midpoint-reducible torus decay | Standard axioms strictly within `[propext, Classical.choice, Quot.sound]`; `leanchecker --fresh` EXIT 0 |
| **2** | `post_szekeres_echo` | Universal all-$m \ge 4$ Szekeres echo `260(+2)` family + $N = 46,127$ tri-residue bridges | Standard axioms strictly within `[propext, Classical.choice, Quot.sound]`; `leanchecker --fresh` EXIT 0 |
| **3** | `torus_cap_bridge` | Pure-kernel Pellegrino exact cap-set bound $r_3(\mathbb{F}_3^4) = 20$ & midpoint-reducible torus density $v_4 \le 20/81$ | 14/14 decls strictly within `[propext, Classical.choice, Quot.sound]` (4 zero-axiom, 3 choice-free); `leanchecker --fresh` EXIT 0 |
| **4** | `mor_q71_counting_bridge` (Dossier Point 37 — Morris–Ortega–Rué `arXiv:2607.17746` Q7.1) | Literal `maskFree_iff_KAPFree`, hereditary $2^{r_k(N)} \le I_k(N)$, multi-extremizer lift $3\cdot 2^{r-1} \le I_k(N)$, container-cover ceiling coupled to scale-drop defect $\Delta = q r_k(m) - r_k(qm)$, exact dyadic defect conservation, uniform doubling caps (`160/137`, `3/2`), Multiplicative Bad-Scale Counting Theorem, and pure-kernel finite census ($k=3, N=1..7$; $k=4, N=1..6$) | 25/25 decls strictly within `[propext, Classical.choice, Quot.sound]` (18/25 choice-free, census `[propext]`); `leanchecker --fresh` EXIT 0 on all 3 modules + Python exact oracle (`3/3` adversarial false controls rejected) |
| **5** | `sa3_refutes_8_over_21` (Dossier Point 26 & Finding #24) | Compact 11-integer closed-form Round-3 Sherali–Adams witness $50/131 > 8/21$ using only 3 triple gap ratios (`1:1, 1:2, 1:3`) and zero 4-point gap-shape tables, plus choice-free `3×3` Cramer specialization bridge (`cramer_3x3_identity`, `poly3_specialization_nonzero`) and 0-axiom 256-atom & strict rational ladder checks | 16/16 decls strictly within `[propext, Classical.choice, Quot.sound]` (0 axioms on `all_256_atoms_nonneg_fin` & `sa3_strict_rational_ladder`, choice-free Cramer); `leanchecker --fresh` EXIT 0 on all 3 modules + Python exact verification across all `397,231` 3-plane intersections of the 162-plane $\mathbb{Q}^3$ arrangement (`min_atom = 0, min_lift = 0`, `3/3` adversarial perturbations rejected) |

## Cryptographic Integrity & Verification Boundaries

- Every Lean 4.35.0 suite compiles cleanly with `autoImplicit = false`, `-DwarningAsError=true`, zero `sorry`, zero `admit`, zero `native_decide`, zero `bv_decide`, and zero custom axioms, and passes independent zero-cache replay via `lake env leanchecker --fresh`.
- The master release pack `Dec14_2026_Breakthroughs` is sealed by a live DigiCert RFC 3161 TSA timestamp (`Dec 15 06:57:33 2026 GMT`, archived in `receipts/dec14_2026_breakthroughs_sha256sums.txt.tsr`).
- For `mor_q71_counting_bridge`, asymptotic Balogh–Morris–Samotij hypergraph container existence is formulated parametrically via an explicit container-cover hypothesis (`ContainerCover`), keeping all proved consequences unconditional on that cover. For `sa3_refutes_8_over_21`, the Lean kernel verifies all 256 atom inequalities, the strict rational ladder `50/131 > 8/21`, and the `3×3` rational Cramer specialization theorem, while the exhaustive 397,231-vertex sweep of the 162-plane $\mathbb{Q}^3$ arrangement is certified by the standalone zero-float Python `Fraction` oracle.
- No external Zenodo DOI, arXiv ID, or Palomar Registry ID is fabricated here; Zenodo-ready metadata (`zenodo_bundle_metadata.json` with structured DataCite `related_identifiers`) and Palomar `formalization.yaml` v0.4 manifests are staged in the release pack pending human authentication and recovery of `submit.palomar-registry.org`.

## Standalone Palomar v0.4 Zero-Mathlib Lean 4.35.0 Repositories (5/5 Independent Kernels PASS)

- [`0thernes/erdos142-morq71-counting-bridge`](https://github.com/0thernes/erdos142-morq71-counting-bridge) @ `d33834a958cf956dc881fe85316807f4dd3767b3` · GitHub Release [`v1.0.0`](https://github.com/0thernes/erdos142-morq71-counting-bridge/releases/tag/v1.0.0) · 5/5 independent kernels PASS (`lean`, `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`) · DigiCert RFC 3161 TSA `Dec 15 13:32:24 2026 GMT`
- [`0thernes/erdos142-sa3-50-over-131`](https://github.com/0thernes/erdos142-sa3-50-over-131) @ `a85cb7838c90139fe2256a9f333a8095751f22a8` · GitHub Release [`v1.0.0`](https://github.com/0thernes/erdos142-sa3-50-over-131/releases/tag/v1.0.0) · 5/5 independent kernels PASS (`lean`, `leanchecker --fresh`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`) · DigiCert RFC 3161 TSA `Dec 15 13:32:24 2026 GMT`

## Live Software Heritage Archival SWHIDs (`2026-12-15T13:28Z`, 6/6 Succeeded)

- `0thernes/erdos-142-atlas` (`v0.27.0` Release): `swh:1:snp:6888979c15d868d891be3146fb2e31b0b5af6cf4`
- `0thernes/erdos-142-frontier-dossier` (`v2.7.0` Release): `swh:1:snp:08d29b53e32c18114f893676ccd86ad691e4c6ff`
- `0thernes/erdos-142-state-of-the-frontier` (`v1.4.0` Release): `swh:1:snp:c0283522b4a7ea190347b027eda884a13dfc68b1`
- `0thernes/erdos-142-ten-frontiers` (`v1.1.0` Release): `swh:1:snp:2b4ec837e6bd46dd571bc8e13c14313603257950`
- `0thernes/0thernes-research-archive` (`v2026.12.15` Release): `swh:1:snp:69cecd09c7fc11372773041b8c2b1d2e3b77846b`
- `0thernes/unsolved-problems-mega-atlas`: `swh:1:snp:487ce5ecfba629a449d3c9cc01d75f42cb0a3e91`
- `0thernes/erdos142-morq71-counting-bridge` (`v1.0.0`, `d33834a9`): `swh:1:snp:a00a3dfa5823176769a917209cb20c967b14c84f` (`2026-12-15T15:41Z`, `succeeded`)
- `0thernes/erdos142-sa3-50-over-131` (`v1.0.0`, `a85cb783`): `swh:1:snp:8cfef199d8b62a9b489aa723df02272426dd8aaa` (`2026-12-15T15:41Z`, `succeeded`)

## Live Minted Zenodo DOIs & Portal Verification (`2026-12-15`)

- **`0thernes/erdos142-morq71-counting-bridge`** (`v1.0.2`, `d33834a9`):
  - **Zenodo Version DOI:** [`10.5281/zenodo.25246094`](https://doi.org/10.5281/zenodo.25246094) · **Concept DOI:** `10.5281/zenodo.25246093`
  - **SWHID:** `swh:1:snp:a00a3dfa5823176769a917209cb20c967b14c84f`
  - **Palomar v0.4 Live Preflight:** **PASSED** (`5 declarations selected by comparator.json`, 0 warnings/errors; submission queued behind Palomar account-wide 30-active-submission HTTP 429 2-hour cooldown)
- **`0thernes/erdos142-sa3-50-over-131`** (`v1.0.2`, `a85cb783`):
  - **Zenodo Version DOI:** [`10.5281/zenodo.25246104`](https://doi.org/10.5281/zenodo.25246104) · **Concept DOI:** `10.5281/zenodo.25246103`
  - **SWHID:** `swh:1:snp:8cfef199d8b62a9b489aa723df02272426dd8aaa`
  - **Palomar v0.4 Live Preflight:** **PASSED** (`5 declarations selected by comparator.json`, 0 warnings/errors; submission queued behind Palomar account-wide 30-active-submission HTTP 429 2-hour cooldown)
- **Ecosystem Portal Checks (`2026-12-15`):** Legacy Zenodo `25000208` & `25000355` confirmed backfilled with ORCID `0009-0006-8168-9648` (`76` total ORCID-linked Zenodo records live); GigaLean `@0thernes` claimed with zero integrity flags & `Palomar Verified` badge on `erdos-142-ten-frontiers`; ORCID `0009-0006-8168-9648` verified at `159` works with DataCite & Zenodo Trusted Organizations active.
