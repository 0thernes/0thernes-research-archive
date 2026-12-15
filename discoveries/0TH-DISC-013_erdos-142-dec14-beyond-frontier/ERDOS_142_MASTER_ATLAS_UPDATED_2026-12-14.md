# Erdős Problem #142 — Master Intelligence Atlas & Beyond-the-Frontier Campaign Synthesis (December 14, 2026 — Post-Execution Update)

**Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)  
**ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)  
**Affiliation:** Independent Researcher, Spokane, Washington, USA  
**Research Lab / Archive:** `0thernes` · [https://github.com/0thernes](https://github.com/0thernes) · `0_0@0thernes.art` · [https://0thernes.art](https://0thernes.art)  
**Licenses:** Code & Formal Proofs `Apache-2.0`; Manuscripts & Documentation `CC-BY-4.0`.

---

## Executive Summary: December 14, 2026 Beyond-the-Frontier Results

This update supersedes the pre-campaign baseline of `ERDOS_142_MASTER_INTELLIGENCE_ATLAS_AND_ATTACK_DOSSIER_2026-12-14.md`. Across five independent mathematical fronts, we executed exact computational discovery, standalone Mathlib-free Lean 4.35.0 formalization (`autoImplicit = false`, zero `sorry`, zero `admit`, zero `native_decide`, zero custom axioms), multi-kernel independent verification (`lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`), and camera-ready AMS-LaTeX preprint production (compiled cleanly with Tectonic, visually verified page-by-page, with arXiv source tarballs and SHA-256 manifests).

### Headline World Records & Formal Breakthroughs

| Front | Breakthrough Result | Previous Benchmark | Verification Status | Manuscript & Lean Package |
|---|---|---|---|---|
| **I. Higher-$k$ ($9 \le k \le 16$) Rankin Constants** | **All 8 new world records** via sharp Period-Exclusion + Cyclotomic-Lift (`ΔC_k = -0.014` to `-0.253`, e.g. `C_14 = 6.160225`, `C_15 = 5.739749`, `C_16 = 5.549463`) | `ZachL111` (Dec 13, 2026): `6.409916`, `5.992833`, `5.796077` | Exact Python `Fraction` dual-Farkas (`p = 3..10`, up to 457 orbits) + Lean 4.35.0 `HigherKRecords` (all 17,045 residue words + `D=2,p=4` Farkas + strict beats), **5/5 operational kernels PASS**, zero `Classical.choice` (`[propext]`/`∅`) | `01_HigherK_WorldRecords/dist/Donahue_2026_HigherK_PeriodExclusion.pdf` & `HigherKRecords/` |
| **II. Behrend $r_3(N)$ Constant ($4c$ / $C_{\mathrm{nat}}$)** | **New world-record 6-tier signed-displacement torus tower**: certified `λ > 58051753/10^8`, **`C_nat < 2.08582892`**, **`4c < 2.50533586`** (first certified below both `2.085829` and `2.505336`!) | `ZachL111` (Dec 13, 2026): certified `C_nat < 2.08583067`, `4c < 2.5053380`; uncertified 1-tier exact `2.08582971` / `2.50533681` | Pure-stdlib exact `Fraction` 64,000-grid certificate (`448,062` evaluations, exact `5L/N^2 = 28773/1280` chord allowance) + Lean 4.35.0 `SignedTowerMultiTier` (Multi-Tier Lemma 2, Corollary 3, all 6 tier margins, exact Taylor log bounds), **5/5 operational kernels PASS** (`[propext, Classical.choice, Quot.sound]`) | `02_SignedTower_4c_and_DirectK4/dist/Donahue_2026_MultiTier_SignedTower.pdf` & `SignedTowerMultiTier/` |
| **III-A. Universal Class-2 Baer Rigidity** | Generalizes Sabatini (`arXiv:2611.14464`) from $k=3$ to **all $k \ge 3$** and **all nilpotency class-2 groups** with 2-divisible commutator subgroup: $r_k(H_n) = r_k((\mathbb{Z}/n\mathbb{Z})^3)$ for all odd $n \ge 3$ and all $k \ge 3$; explicit $H_2$ counterexample | Sabatini `arXiv:2611.14464` ($k=3$ only); `Chart5.lean` ($H_5, k=5$ only) | Lean 4.35.0 `UniversalBaer` (990 LOC), **5/5 operational kernels PASS**, zero `Classical.choice` (`[propext, Quot.sound]`) | `03_AG35_Exact70_and_BaerUniversal/dist/Donahue_2026_UniversalBaer_and_AG35Geometry.pdf` & `UniversalBaer/` |
| **III-B. Complete $\mathrm{AG}(3,5)$ $54$-Blocker Realization** | Closes 100% of `Pencil54.lean`'s abstract-incidence gap directly from $B : \mathbb{F}_5^3 \to \mathrm{Bool}$: Brouwer–Schrijver `|Q| >= 9` in $\mathrm{AG}(2,5)$, sharpness cross, line-pencil sum over 775 lines, exact 4,650-flag balance, forced 4 parallel-class profiles | `Pencil54.lean` (abstract incidence axioms only); Bronder `Aargau` ($r_5(\mathbb{F}_5^3) \le 72$) | Lean 4.35.0 `AG35Geometry` (2,287 LOC), **5/5 operational kernels PASS** (`[propext, Classical.choice, Quot.sound]`) | `03_AG35_Exact70_and_BaerUniversal/dist/Donahue_2026_UniversalBaer_and_AG35Geometry.pdf` & `AG35Geometry/` |
| **IV. Q9 Log-Concavity & Constructive $k$-AP Games** | Unconditional low-rank log-concavity ($r \le 3$), exact Rigid-Jump + Lower-Rank Bulk failure theorem + infinite hereditary failure family for every $r \ge 3, m \ge r^2+1$; full zero-Mathlib constructive Erdős–Selfridge theorem (`argmaxContrib`) certifying $k=5$ ($N \le 13$), $k=6$ ($N \le 20$), $k=7$ ($N \le 30$) + exact minimax $M_{\mathrm{MF}}(3)=5$ | Empirical Q9 interval observations (`N = 58..122`); unformalized game search | Lean 4.35.0 `Q9LogConcavityAndGames`, **5/5 operational kernels PASS**, zero `Classical.choice` (`[propext, Quot.sound]`) | `04_Q9_LogConcavity_and_Games_Lean4/dist/Donahue_2026_Q9_LogConcavity_and_Games.pdf` & `Q9LogConcavityAndGames/` |
| **V. Raghavan Thm 4.9 Erratum & Stranded Suites Harvest** | Exact counterexample to unbalanced Theorem 4.9 of Raghavan (`arXiv:2603.27045v3`) on $\mathbb{Z}/3\mathbb{Z}$, exact balanced repair $(\mu_X * \mu_{-X})^{*q}$, all cleared-denominator numerical/sharpness budgets ($q=8$ fails, $q=9$ succeeds); full inventory & SHA-256 manifest of **22,260 stranded `.lean` files** across `L:\Erdos 142` | Unrepaired preprint statement; uncatalogued local Lean suites | Lean 4.35.0 `RaghavanErratum`, **5/5 operational kernels PASS**, zero `Classical.choice` (`[propext, Quot.sound]`) | `05_Raghavan_Erratum_and_Stranded_Harvest/dist/Donahue_2026_Raghavan_Thm49_Erratum.pdf` & `RaghavanErratum/` |

---

## Detailed Tables of New World Records

### 1. Higher-$k$ Progression-Free Asymptotic Constants ($k = 9 \dots 16$, $n = 4$)

Using Rankin's formula $C_k = 4 \left(8 \gamma \log_2(1/\rho_1) \log_2(1/\rho_2) \log_2(1/\rho_4)\right)^{1/4}$ with Stage 1 ($\rho_1$) and Stage 4 ($\gamma$) retained from Lewis (`ZachL111`, Dec 13, 2026):

| $k$ | $\rho_1$ | $\gamma$ | New $\rho_2$ (exact) | New $\rho_4$ (exact) | `ZachL111` $C_k$ | **New $C_k$** | $\Delta C_k$ |
|---:|---|---|---|---|---:|---:|---:|
| 9 | `3/4` | `1` | `367/1080` (`0.339815`) | `1/16` (`0.062500`) | `8.544244` | **`8.530097`** | `-0.014147` |
| 10 | `4/5` | `1` | `31/90` (`0.344444`) | `134029487/2113843200` (`0.063406`) | `7.994873` | **`7.969613`** | `-0.025260` |
| 11 | `4/5` | `4/5` | `377/1080` (`0.349074`) | `12126889/181258560` (`0.066904`) | `7.523650` | **`7.476636`** | `-0.047014` |
| 12 | `4/5` | `4/5` | `3319/9450` (`0.351217`) | `35317/492800` (`0.071666`) | `7.482314` | **`7.417831`** | `-0.064482` |
| 13 | `49/60` | `2/3` | `559/1575` (`0.354921`) | `685/9504` (`0.072075`) | `6.954783` | **`6.896460`** | `-0.058323` |
| 14 | `5/6` | `2/3` | `3659/8800` (`0.415795`) | `14587/131040` (`0.111317`) | `6.409916` | **`6.160225`** | `-0.249692` |
| 15 | `17/20` | `4/7` | `33311/79200` (`0.420593`) | `43027/386100` (`0.111440`) | `5.992833` | **`5.739749`** | `-0.253084` |
| 16 | `17/20` | `1/2` | `33311/79200` (`0.420593`) | `6329/56628` (`0.111764`) | `5.796077` | **`5.549463`** | `-0.246614` |

### 2. Multi-Tier ($K = 6$) Signed-Displacement Torus Tower for $r_3(N)$

Parameters: $w = 339/500 = 0.678$, $g = -1/6$, $N = 64{,}000$, 6 strictly monotone rational tiers:
- $t = (3/5000, 7/5000, 1/400, 19/5000, 27/5000, 73/10000)$
- $r = (227/100000, 269/50000, 193/20000, 1469/100000, 209/10000, 113/4000)$
- Exact witness: `02_SignedTower_4c_and_DirectK4/witness_k6_N64000.txt` (`sha256: e7d493e82afc7249fd86ca8461f39523394f31f2192bfb5d7fae606ec72398a4`)
- Certified rate across 448,062 exact `Fraction` evaluations (`5L/N^2 = 28773/1280`): $\lambda = 0.580517535000\dots > 58051753/10^8$
- Certified bounds: **$C_{\mathrm{nat}} < 2.08582892$** and **$4c = C_2 < 2.50533586$** (machine-checked via exact rational Taylor series in `SignedTowerMultiTier`).

---

## External Frontier Landscape (Verified as of December 14, 2026)

- **Zachary J. Lewis (`ZachL111/erdos-142`):** Dec 13, 2026 signed-displacement 1-tier torus tower (`4c < 2.5053380`, `C_nat < 2.08583067`) and periodic-component higher-$k$ bounds ($k = 9..16$) — **both strictly surpassed in this campaign**, while fully crediting Lewis's foundational signed-displacement and periodic-decomposition lemmas.
- **M. Pokulevskii (`pokulevskii`):** Independent torus-tower envelope (`C_nat < 2.085860`, `4c < 2.505372`); now surpassed by Lewis's 1-tier and our 6-tier multi-tier staircase.
- **A. Raghavan (`arXiv:2603.27045v3`):** Kelley–Meka / Bloom–Sisask $r_3(N)$ upper bound; Theorem 4.9 translational bug documented and cleanly repaired via $(\mu_X * \mu_{-X})^{*q}$ in `RaghavanErratum`.
- **J. Bronder (`Aargau/r5-f5-3-upper-bound`):** Lean 4 upper bound $r_5(\mathbb{F}_5^3) \le 72$; our `AG35Geometry` closes the complete concrete geometric realization from $B : \mathbb{F}_5^3 \to \mathrm{Bool}$ down to the 4 remaining 54-blocker profiles for $r_5(\mathrm{AG}(3,5)) = 70$.
- **L. Sabatini (`arXiv:2611.14464`):** Class-2 group $r_3(G)$ reduction; generalized to ALL $k \ge 3$ and all odd-order class-2 groups in `UniversalBaer`.
- **Active GitHub Ecosystem (`c0ldzy17`, `dhrstrijker`, `go6602`):** Monitored and catalogued; none supersede the exact world records or zero-Mathlib 5-kernel formalizations delivered here.

---

## Independent Multi-Kernel Verification Policy & Honest Boundaries

All 6 new standalone Lean 4.35.0 packages are built with `autoImplicit = false`, zero Mathlib, zero `sorry`, zero `admit`, zero `native_decide`, zero `bv_decide`, and zero custom axioms, and audited sequentially across 5 operational independent Lean 4 kernels (`lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`) with full non-empty `.export` files (1.4 MB to 15.9 MB). Note that the Windows `v4.35.0` elan toolchain binary `lean4lean.exe` has an upstream olean header incompatibility even on `Init/Prelude.olean`.

**Exact Machine-Checked Axiom Boundaries:**
- **Zero `Classical.choice` (`∅`, `[propext]`, or `[propext, Quot.sound]`):** `HigherKRecords`, `UniversalBaer`, `Q9LogConcavityAndGames`, `RaghavanErratum`.
- **Standard Lean 4 axioms (`[propext, Classical.choice, Quot.sound]`):** `SignedTowerMultiTier` (`Solution.proof2`: `[propext, Quot.sound]`, `NonVacuity`: `∅`), `AG35Geometry`.

**Honest Verification Boundaries:**
- `HigherKRecords`: Lean 4 verifies all 17,045 finite residue words, Lagrange degree-4 annihilation, `D=2, p=4` dual-Farkas exclusion, and all 8 strict rational beats; the full `p = 4..10` dual-Farkas sweep (up to 457 orbits) is verified in exact Python `Fraction` (`verify_all_8_records.py`), and Rankin composition/binning transfer is proved in prose.
- `SignedTowerMultiTier`: Lean 4 verifies Multi-Tier Lemma 2, Corollary 3, all 6 tier scalar margins/Lipschitz `< 40`, and Taylor-series log bounds; the 448,062-point piecewise-linear grid check runs in pure exact Python `Fraction` (`verify_k6_exact.py`), and compactness/integer transfer follows Lewis in prose.
- `AG35Geometry`: Lean 4 closes 100% of the concrete geometric realization from $B : \mathbb{F}_5^3 \to \mathrm{Bool}$ through the 4 forced parallel-class profiles; refutation of those 4 finite profiles (`r_5(AG(3,5)) <= 70`) remains in external C++ branch-and-bound (`search.cpp`), with LRAT/DRAT proof-trace certification remaining open.
- `Q9LogConcavityAndGames`: Infinite hereditary failure family proved for all $r \ge 3, m \ge r^2+1$; infinite interval 3-AP family failure and Lean-internal certification of $M_{\mathrm{MF}}(5)=28$ / $M_{\mathrm{BF}}(5)=32$ remain open.
- **No unverified external claims:** No Zenodo DOIs, arXiv IDs, Palomar IDs, or SWHIDs have been fabricated for the December 14 preprints; all artifacts carry local SHA-256 manifests and arXiv-ready source tarballs ready for manual human deposit.
