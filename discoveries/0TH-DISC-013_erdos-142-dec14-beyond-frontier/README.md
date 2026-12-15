# 0TH-DISC-013 — Erdős Problem #142 Beyond-the-Frontier Campaign (December 14, 2026)

- **Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)
- **ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **GitHub / Contact:** `https://github.com/0thernes` · `0_0@0thernes.art` · `https://0thernes.art`
- **Licenses:** Code & Lean 4 formalizations `Apache-2.0`; Manuscripts & documentation `CC-BY-4.0`.
- **Canonical Frontier Update Commit (Pushed):** `0thernes/erdos-142-state-of-the-frontier@c5d59c0`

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
