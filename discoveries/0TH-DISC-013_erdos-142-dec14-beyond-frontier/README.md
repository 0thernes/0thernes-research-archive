# 0TH-DISC-013 — Erdős Problem #142 Beyond-the-Frontier Campaign (December 14, 2026)

- **Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)
- **ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **GitHub / Contact:** `https://github.com/0thernes` · `0_0@0thernes.art` · `https://0thernes.art`
- **Licenses:** Code & Lean 4 formalizations `Apache-2.0`; Manuscripts & documentation `CC-BY-4.0`.
- **Canonical Pushed Commits (`main`, strictly `main`-only):** `erdos-142-atlas@6e17a9da` (`v0.27.0`), `erdos-142-frontier-dossier@d718c4f` (`v2.7.0`), `erdos-142-state-of-the-frontier@e1402c8` (`v1.4.0`), `erdos-142-ten-frontiers@1e5df2f` (`v1.0.1`), `zero-error-torus-frontier@98667e3`, `simplex-laver-frontier@3cb2d6c`
- **Live Software Heritage Archival Snapshots (Minted 2026-12-15T04:40Z–05:36Z, all `accepted` / `succeeded` / `full`):**
  - `erdos-142-atlas` (`6e17a9da`, request `2763894`): `swh:1:snp:547465f69732c3613748872cde8c32151f455b42` (prior `96ee855d`, request `2763757`: `swh:1:snp:91f18e00c171997bd1586cc2b0dbf7d63b40d8c3`)
  - `erdos-142-frontier-dossier` (`d718c4f`, request `2763758`): `swh:1:snp:845501edb872640e0e558bdba407df83b429c939`
  - `erdos-142-ten-frontiers` (`1e5df2f`, request `2763759`): `swh:1:snp:f9c5813f2f2f175a05b469cbb55b4d29409fa40a`
  - `erdos-142-state-of-the-frontier` (`e1402c8`, request `2763761`): `swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92`
  - `zero-error-torus-frontier` (`98667e3`, request `2763895`): `swh:1:snp:3c81503d89c17559cde8b375679e1eb12337575b` (prior `5985170`, request `2763762`: `swh:1:snp:ca4e66dd2733f7f13e645871d3d013eac5cee596`)
  - `simplex-laver-frontier` (`3cb2d6c`, request `2763892`): `swh:1:snp:a55eda4af8de0fea4637127b1da3deda19a2cde5`
  - `0thernes-research-archive` (`64895ad`, request `2763893`): `swh:1:snp:ca7048c5105dc62e6a49864ccc21044fe383bbc0`

## Contents

1. **Five Frozen Camera-Ready Preprints (`pdfs/`) & arXiv Source Tarballs (`tarballs/`):**
   - `Donahue_2026_HigherK_PeriodExclusion.pdf`: All 8 new higher-$k$ ($9 \le k \le 16$) world-record constants beating `ZachL111` (Dec 13, 2026) via sharp Period-Exclusion + Cyclotomic-Lift (`C_14 = 6.160225`, `C_15 = 5.739749`, `C_16 = 5.549463`, dropping `0.247–0.253`).
   - `Donahue_2026_MultiTier_SignedTower.pdf`: New world-record 6-tier signed-displacement torus tower (`N = 64,000`, 448,062 exact `Fraction` checks, `λ > 58051753/10^8`), certifying **`C_nat < 2.08582892`** and **`4c < 2.50533586`** (first certified below both `2.085829` and `2.505336`).
   - `Donahue_2026_UniversalBaer_and_AG35Geometry.pdf`: Universal class-2 Baer $k$-AP rigidity for ALL $k \ge 3$ and all odd-order class-2 groups (`r_k(H_n) = r_k((Z/nZ)^3)`) + complete concrete geometric realization of the `AG(3,5)` 54-blocker flag certificate directly from `B : F_5^3 -> Bool`.
   - `Donahue_2026_Q9_LogConcavity_and_Games.pdf`: Unconditional low-rank log-concavity (`r <= 3`), exact Rigid-Jump + Lower-Rank Bulk failure criterion with infinite hereditary failure family (`r >= 3, m >= r^2+1`), constructive zero-Mathlib Erdős–Selfridge theorem (`k = 5..7`), and exact minimax proof of `M_MF(3) = 5`.
   - `Donahue_2026_Raghavan_Thm49_Erratum.pdf`: Literal `Z/3Z` counterexample and exact balanced symmetrization repair `(\mu_X * \mu_{-X})^{*q}` for Theorem 4.9 of Raghavan (`arXiv:2603.27045v3`) + cleared-denominator sharpness budgets.
2. **Independent Multi-Kernel Verification Matrix (`manifests/kernel_audit_6packages.json`):**
   All 6 standalone Mathlib-free Lean 4.35.0 packages (`HigherKRecords`, `SignedTowerMultiTier`, `UniversalBaer`, `AG35Geometry`, `Q9LogConcavityAndGames`, `RaghavanErratum`) pass **5/5 operational independent kernels** (`lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`) on full 1.4 MB–15.9 MB exports (upstream Windows elan `v4.35.0` `lean4lean.exe` has a header mismatch even on `Init/Prelude.olean`).
3. **Master Atlas, Outreach Notes, and Stranded Suites Manifest (`manifests/`):**
   - `ERDOS_142_MASTER_ATLAS_UPDATED_2026-12-14.md`
   - `OUTREACH_NOTES_2026-12-14.md`
   - `manifests/STRANDED_SUITES_INVENTORY.md` (22,260 stranded `.lean` files hashed across `L:\Erdos 142`)
   - `manifests/verified_8_records.json`

4. **Two Additional Palomar-Packaged Lean 4 Breakthrough Preprints & SHA-256 Manifests (`pdfs/`, `manifests/`):**
   - `Donahue_2026_all_k_uniform_doubling.pdf` (SHA-256 `e6d832f185d3fb90834acbdc7ed63ffad3f365457c4806b168611dc49cffbf21`, manifest `manifests/BreakthroughSuite1_UniformDoublingK_SHA256SUMS.txt`): **Breakthrough Suite 1** (`lab/uniform_doubling_k/` in Atlas & Dossier) — zero-Mathlib Lean 4.35.0 (`leanchecker` PASS on `PalomarSolution` & `NonVacuity`, 15/15 strictly `[propext, Classical.choice, Quot.sound]`, 3 negative `Falsify/*.lean` controls rejected) proving sharp all-$k$ uniform interval doubling matching the universal ceiling $2 - 1/\lceil k/2 \rceil$ to leading constant $2/k$, plus 7 dual-certified rational doubling bounds strictly surpassing $3/2$ for $k \ge 6, 7, 8, 9, 10, 12, 16$ and exact integer binary-tree Cantor packing corollaries for $k \ge 20, 32, 64, 128$.
   - `Donahue_2026_planar_notch_obstruction.pdf` (SHA-256 `9659cfc08758c302a0dca4495b9b530f281c53153f5c40fb3f194a19c7352c3e`, manifest `manifests/BreakthroughSuite2_PlanarNotchObstruction_SHA256SUMS.txt`): **Breakthrough Suite 2** (`lab/planar_notch_obstruction/` in Atlas & Dossier) — Lean 4.37.0-rc1 + Mathlib (`c47f9ad906c5ec32a953f99911b446cd26dcc123`, `lake build` 5,757/5,757 exit 0, `leanchecker` PASS on `PalomarSolution` & `NonVacuity`, 9/9 strictly `[propext, Classical.choice, Quot.sound]`, 3 negative `Falsify/*.lean` controls rejected, exact zero-float Python `Fraction` verifier across 5 $\beta$ regimes) proving directly over Mathlib $\mathbb{R}^2$ and 2D Lebesgue outer measure—with zero measurability assumption on $S$ or $f$—that no midpoint-subadditive potential exists on $R_\beta \setminus S$ across the entire continuous regime $\beta \in (1/12, 1/8]$ (including $\beta = 1/10$ and exact upper endpoint $\beta = 1/8$), yielding $K \ge \exp(\Omega_\beta(\delta^{-1/2}))$.

5. **Preprint #6, Package #7 (`Erdos142Foundations`), Forensic Audits & Complete 50-Point Dossier Audit (December 15, 2026):**
   - `pdfs/Donahue_2026_Erdos142_Foundations_and_Audits.pdf` & `tarballs/Donahue_2026_Erdos142_Foundations_and_Audits_arxiv.tar.gz`: Game-proof formal specification of Erdős #142 (`ElemExpr`, `PolyBoundedCost`, formally excluding `#14031`'s $2^N$ exhaustive soft-max exploit), exact log-periodic dimension-rounding oscillation theorem (`1/(4m+2) < (2m+1)-2*sqrt(m(m+1)) < 1/(4m+1)` with exact polynomial remainders `+1` and `+4m`, zero `Classical.choice`), machine-checked continuum 4-AP `HHLL` Karamata & 3-line signed-sum obstructions, OpenAI Family 159 forensic audit, and independent native Windows Lean 4.34.1 replay of `c0ldzy17/roth-subquarter`.
   - `manifests/kernel_audit_7packages.json`: All **7/7** standalone Mathlib-free Lean 4.35.0 packages (`HigherKRecords`, `SignedTowerMultiTier`, `UniversalBaer`, `AG35Geometry`, `Q9LogConcavityAndGames`, `RaghavanErratum`, `Erdos142Foundations`) pass **5/5** operational independent kernels (`lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`).
   - `manifests/ROTH_SUBQUARTER_INDEPENDENT_REPLAY_REPORT.md` & `manifests/roth_subquarter_independent_replay_receipt_windows.json`: Independent native Windows (`x86_64-w64-windows-gnu`, Lean 4.34.1, Mathlib `d13f23b7`) verification of `c0ldzy17/roth-subquarter@cc026e03` (`4,066` Lake jobs, `3,139` declarations strictly `[Classical.choice, Quot.sound, propext]`, `221/221` modules replayed via `LeanChecker.replayFromImports`, bit-exact POSIX-parts LF digest `b995c774...8b30bc89`).
   - `manifests/OPENAI_FAMILY159_GAP_AUDIT.md`: Line-by-line forensic proof pinpointing the exact 3 Lean declarations (`Model.lean:L31-38`, `RelativePatchAmplification.lean:L69-70`, `AmplificationFinalCostGrowth.lean:L46-48` feeding `UniformRelativePatchSource.lean:L499-544`) forcing OpenAI Family 159's Lean proof to double-logarithmic $\exp(-c(\log\log N)^{1+\eta})$.
   - `50_POINT_DOSSIER_COMPLETION_AUDIT_2026-12-14.md` & `manifests/swh_save_receipts_2026-12-14.json`: Complete honest status ledger across all 50 points of the December 14 Master Attack Dossier.
