# Technical Outreach & Submission Notes — Erdős Problem #142 (December 14–15, 2026)

**Sender:** Alexander Stephen Donahue (`0_0@0thernes.art`, ORCID `0009-0006-8168-9648`, Independent Researcher, Spokane, Washington, USA)  
**Repository Hub:** `https://github.com/0thernes`

---

## 1. Note to Zachary J. Lewis (`ZachL111`) — Multi-Tier Signed-Displacement Torus Tower & Higher-$k$ Period-Exclusion Improvements

**Subject:** Building on your Dec 13 signed-displacement & periodic-component papers: 6-tier `4c < 2.50533586` (`C < 2.08582892`) and improvements across all `k = 9..16`

Hi Zachary,

First, congratulations on your December 13 preprints on signed-displacement torus towers and periodic components in higher-$k$ progression-free sets — both mechanisms are remarkably clean and pushed the frontier forward dramatically.

Building directly on your two frameworks (with full attribution to your Lemma 2 / Corollary 3 and periodic decomposition / sum-of-squares lemmas), I wanted to share two concrete strengthenings completed today, both paired with exact rational Python verifiers and standalone zero-Mathlib Lean 4.35.0 formalizations:

1. **Multi-Tier Signed-Displacement Torus Tower ($K = 6$) for $r_3(N)$:**
   - In your Lemma 2 induction, the one-sided contraction $s'_j + \sigma'_j \ell_{m'_j} - U'_j \le r_{m'_j} w/3 + \ell_{m'_j} - t_{m'_j} < 0$ holds independently per child even when three children enter *distinct* active tiers $m'_1, m'_2, m'_3 \in \{1,\dots,K\}$, and Corollary 3's zero-separation $(-1)$-carry only occurs when all three incoming states $(z, \sigma, m)$ coincide (hence selecting the same deterministic tier $m'$).
   - Replacing the single active tier with a 6-tier rational staircase at $(w, g) = (339/500, -1/6)$ on $N = 64{,}000$ (`448,062` exact `Fraction` checks with exact `5L/N^2 = 28773/1280` chord allowance, `52.5/(2w) = 38.7168 < 40`) certifies:
     - $\lambda > 58051753 / 10^8 = 0.58051753$ (worst adjusted ratio `0.580517535000...` at row 0, $z = -4799/12800$),
     - **$C_{\mathrm{nat}} < 2.08582892$** (first certified below `2.085829`, also below the uncertified 1-tier exact `2.08582971`),
     - **$4c = C_2 < 2.50533586$** (first certified below `2.505336`).
   - Multi-tier Lemma 2, Corollary 3, all 6 tier margins, and exact Taylor-series logarithm bounds are machine-checked in `SignedTowerMultiTier` (5/5 operational independent Lean 4 kernels).

2. **Period-Exclusion + Cyclotomic-Lift Improvements for ALL $k = 9\dots 16$:**
   - Decoupling the decomposition period bound $r$ from the sum-of-squares period bound $r'$ via exhaustive exact rational Farkas duality across all primitive mean-zero orbits $a \in \{-1,0,1\}^p$ ($p \le 10$, up to 457 orbits) lifts Stage 2 ($D=2$) to $U_{\max} = 2/5$ ($k=9..13$) and $5/11$ ($k=14..16$, killing one sign of the unique low-amplitude $p=5$ orbit $(-1,0,1,-1,1)$ via unequal intervals and eliminating the opposite sign via DFT non-vanishing $\widehat{u}(1) = -1/\sqrt{5} \ne 0$), and lifts Stage 3 ($D=4$) to $5/48, 3/28, 7/64, 1/9$ ($k=10..13$) and $9/80, 9/80, 5/44$ ($k=14..16$, killing one sign of the unique $p=3$ orbit via zero-charge 6-node quartic divided-difference tests).
   - Every length $9 \le k \le 16$ improves strictly:
     - `k=9`:  `8.544244 -> 8.530097`
     - `k=10`: `7.994873 -> 7.969613`
     - `k=11`: `7.523650 -> 7.476636`
     - `k=12`: `7.482314 -> 7.417831`
     - `k=13`: `6.954783 -> 6.896460`
     - `k=14`: `6.409916 -> 6.160225` (`-0.249692`)
     - `k=15`: `5.992833 -> 5.739749` (`-0.253084`)
     - `k=16`: `5.796077 -> 5.549463` (`-0.246614`)
   - All 17,045 finite residue words, Lagrange degree-4 annihilation checks, `D=2, p=4` dual-Farkas orbit exclusions, and strict rational comparisons are machine-checked in `HigherKRecords` (5/5 operational Lean 4 kernels, zero `Classical.choice`).

Happy to send over the PDFs, Lean repos, and exact Python verifiers whenever helpful!

Best regards,  
Alexander Stephen Donahue  
Independent Researcher, Spokane, Washington  
ORCID: `0009-0006-8168-9648`

---

## 2. Note to Rushil Raghavan (cc: Terence Tao / Kelley–Meka Formalizers) — Localized Erratum & Repair for Theorem 4.9 of `arXiv:2603.27045v3` (Point 13)

**Subject:** Localized translational erratum and exact symmetrized repair for Theorem 4.9 of `arXiv:2603.27045v3` (with Lean 4 verification)

Dear Rushil,

While auditing the almost-periodicity step of your preprint *Improved Bounds for 3-Progressions* (`arXiv:2603.27045v3`), I noticed a small localized translational omission in the literal statement of Theorem 4.9, which has a clean one-line repair that leaves all downstream parameters and the main theorem completely intact:

- **Literal counterexample:** On $G = \mathbb{Z}/3\mathbb{Z}$, set $A = M = L = \{0\}$ and $S = \{1\}$. Then $|A + S| = 1 = |A|$ (doubling $K = 1$, density $\eta = 1$) and $f := \mathbf{1}_A * \mathbf{1}_M * \mathbf{1}_L = \mathbf{1}_{\{0\}}$. Every nonempty subset $X \subseteq S$ is forced to be $X = \{1\}$, whose unbalanced one-sided convolution $(\mu_X^{*1} * f)(0) = 0$ while $f(0) = 1$, violating the asserted $L^\infty$ approximation for $q = 1, \varepsilon = 1/2$ with error $1 > 1/2$.
- **Exact repair:** Replacing the unbalanced power $\mu_X^{*q}$ by the symmetric difference-of-shifts convolution power $(\mu_X * \mu_{-X})^{*q}$ restores exact invariance $(\mu_X * \mu_{-X})^{*q} * f = f$ for all $q \in \mathbb{N}$ by cancelling arbitrary coset shifts, without changing the Fourier/Croot–Sisask sampling budgets or asymptotic constants.
- **Verification:** Both the literal counterexample, the exact symmetrized repair, and the cleared-denominator numerical/sharpness budgets ($q = 8$ failing vs. $q = 9$ succeeding) are packaged in a standalone, Mathlib-free Lean 4.35.0 module `RaghavanErratum` passing 5/5 operational independent Lean 4 kernels with zero `Classical.choice`, accompanied by a concise technical note.

Please let me know if you would like a copy of the PDF and Lean repository for the next revision of `arXiv:2603.27045`.

Best regards,  
Alexander Stephen Donahue  
ORCID: `0009-0006-8168-9648`

---

## 3. Reply to Danil Pokulevskii (`@555tery`) on `0thernes/quandle-orbit-conduit-frontier#1` (Point 41)

**Target URL:** `https://github.com/0thernes/quandle-orbit-conduit-frontier/issues/1`

Hi Danil (`@555tery`),

Thank you very much for flagging the attribution wording on BCNW Q5.25 Part 2 — and apologies for the delayed reply during our December 14 verification pass! You are completely right to want exact credit boundaries recorded clearly. I will update the attribution note in `quandle-orbit-conduit-frontier` and the corresponding `R116` row in `0thernes-research-archive` so your prior contribution is credited explicitly with commit/issue pointers.

Separately, thank you again for your earlier collaboration on `erdos-142-atlas#6` and congratulations on your Palomar mechanical verification (`PALOMAR-2026-12-13-000020`) on `teorth/optimizationproblems/constants/4c.md`! We also just completed an independent local Lean 4.34.1 replay of `c0ldzy17/roth-subquarter`, a 6-tier signed-displacement tower certifying `4c < 2.50533586`, and an updated `erdos-142-state-of-the-frontier` addendum. Happy to stay in sync whenever helpful!

Best regards,  
Alexander (`@0thernes`)

---

## 4. Note to Authors Formalized Under `PALOMAR-2026-12-07-000031` & TheoremRadar (Point 17)

**Recipients:**
- **Christian Elsholtz, Jakob Führer, Erik Füredi, Benedek Kovács, Péter Pál Pach, Dániel G. Simon, & Nóra Velich** (`arXiv:2310.03382`) and **Arnd Roth** (`arXiv:2611.40206`)
- **Bence Csajbók & Zoltán Lóránt Nagy** (ELTE / HUN-REN) — `arXiv:2606.30186`
- **Sankeerth Rao Karingula & Shachar Lovett** (UCSD) — `arXiv:2609.27044`
- **Luca Sabatini** (Warwick / Florence) — `arXiv:2611.14464`
- **Justin Bronder (`Aargau`)** — `Aargau/r5-f5-3-upper-bound`

**Subject:** Machine-checked zero-Mathlib Lean 4 formalizations & extensions of your recent arithmetic-progression preprints (`PALOMAR-2026-12-07-000031`)

Dear colleagues,

I wanted to share a brief update that your recent work is formally verified in Lean 4 under Palomar Registry entry `PALOMAR-2026-12-07-000031` (`0thernes/erdos-142-ten-frontiers`, indexed on TheoremRadar), along with two new Dec 14–15 standalone, Mathlib-free Lean 4.35.0 extensions audited across 5 independent kernels:

1. **`UniversalBaer` (990 LOC, zero `Classical.choice`):** Extends the class-2 Baer correspondence (`arXiv:2611.14464`) from $3$-APs to **every** length $k \ge 3$ and **every** nilpotency class-2 group $G$ with a 2-divisible central commutator subgroup, proving $a \circ (d \cdot h(a,d)^{-1})^{\circ j} = a d^j$ and hence $r_k(H_n) = r_k((\mathbb{Z}/n\mathbb{Z})^3)$ for every odd $n \ge 3$ and every $k \ge 3$ (plus an explicit $H_2$ counterexample showing odd order is necessary).
2. **`AG35Geometry` (2,287 LOC):** Eliminates every abstract incidence axiom from `Pencil54.lean` directly on concrete indicator functions $B : \mathbb{F}_5^3 \to \mathrm{Bool}$, machine-checking Brouwer–Schrijver $|Q| \ge 9$ in $\mathrm{AG}(2,5)$ (with sharpness witness), the 3D line-pencil partition across all 775 lines, the exact 4,650-flag balance identity, and the crown theorem forcing one of the four parallel-class profiles $(9,9,9,9,18)$, $(9,9,9,10,17)$, $(9,9,9,11,16)$, or $(9,9,10,10,16)$ (leaving only LRAT/DRAT proof-trace certification of those 4 finite profiles open).

Happy to share the PDFs and Lean packages directly for any v2/journal revision.

Best regards,  
Alexander Stephen Donahue  
Independent Researcher, Spokane, Washington  
ORCID: `0009-0006-8168-9648`

---

## 5. Community / PR Notes for `teorth/optimizationproblems`, `google-deepmind/formal-conjectures`, and Lean Zulip (Points 15, 20, 36)

1. **`teorth/optimizationproblems` (`constants/4a.md` & `constants/4c.md`):**
   - `4a.md` (**OPEN LIVE AS PR `#857`** — `https://github.com/teorth/optimizationproblems/pull/857`): `0thernes/erdos-142-atlas@43a4827/lab/capset_world_record` certifying `C_4 > 2.2297163382*` (2D exact + Lean Perron) / `2.2297163214*` (1D zero-Mathlib Lean 4.36.0 kernel, beating `[Gu2026]` `2.229710563*` by `+5.775e-6`).
   - `4c.md`: Note that Alex Gu (`FireflySentinel/optimization-constants-llm-experiment@313f0c2`, merged into `teorth/optimizationproblems` PR `#840` on 2026-12-15 `06:02Z`) leads overall at `C_4c < 2.505333822*` ($\lambda = 14512951/25000000$, row-state $h$-memory Python checker); our $K=6$ (`2.50533586`) and $K=16$ (`2.50533574`, `0thernes/erdos-142-behrend-4c-multitier`, DOI `10.5281/zenodo.25226958`) signed-displacement multi-tier towers surpass `ZachL111` (`2.5053379476`) and the 1-tier ceiling across 6 Lean 4.35.0 kernels.
2. **`google-deepmind/formal-conjectures` & `lefttosolve2/open-math-agents` (Point 36):**
   - Propose upgrading `FormalConjectures/ErdosProblems/142.lean` (`#8740`) with `Erdos142Foundations.ElemExpr` + `PolyBoundedCost`, accompanied by our kernel-checked proof `exhaustive_subset_oracle_excluded` permanently closing the `#14031` $2^N$ soft-max specification loophole.
3. **Lean Zulip `#announce` / `#mathlib4` (Point 20):**
   - Announce: (a) independent local Lean 4.34.1 verification verdict on `c0ldzy17/roth-subquarter`, (b) forensic source-code diff of OpenAI Family 159's single-log PDF vs. double-log Lean theorem (`OAI/Combinatorics/Progressions`), (c) Raghavan Theorem 4.9 counterexample & repair, and (d) 7 standalone zero-Mathlib Lean 4.35.0 packages passing 5 independent kernels.

---

## 6. Archival & Platform Checklist (Human-Auth Execution — Zenodo / arXiv / Palomar / ORCID / GigaLean / Scholar)

All **6** preprints have camera-ready PDFs, clean `arxiv_submission.tar.gz` archives, and `CHECKSUMS.sha256` manifests; all **7** Lean 4.35.0 packages have `Challenge.lean`, `Solution.lean`, `NonVacuity.lean`, `VerifyAxioms.lean`, `comparator.json`, and `formalization.yaml`:

1. **Software Heritage (ALREADY ARCHIVED LIVE — Dec 15, 2026, `swh_save_receipts_2026-12-14.json`, ALL 5 `succeeded`):**
   - `erdos-142-state-of-the-frontier`: `swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92` (SWH `id=2763761`, fixed former HTTP 404)
   - `erdos-142-ten-frontiers`: `swh:1:snp:f9c5813f2f2f175a05b469cbb55b4d29409fa40a` (SWH `id=2763759`, fixed former HTTP 404)
   - `erdos-142-atlas`: `swh:1:snp:91f18e00c171997bd1586cc2b0dbf7d63b40d8c3` (SWH `id=2763757`)
   - `0thernes-research-archive`: `swh:1:snp:8f5d3c3061c0d0d16300c241ac2a7675b23105ae` (SWH `id=2763745`)
   - `erdos-142-frontier-dossier`: `swh:1:snp:845501edb872640e0e558bdba407df83b429c939` (SWH `id=2763758`)
2. **Zenodo / arXiv (Human Login Required — Zero Tokens in Local Env):**
   - Upload each `dist/arxiv_submission.tar.gz` and frozen `dist/*.pdf` with dual licenses (`Apache-2.0` code / `CC-BY-4.0` paper), ORCID `0009-0006-8168-9648`, affiliation `Independent Researcher, Spokane, Washington, USA`, structured DataCite `related_identifiers` (`Cites`, `IsSupplementTo`), and transparent AI-assistance disclosure.
   - Attach ORCID `0009-0006-8168-9648` to orphan Zenodo records `25000208` & `25000355` (Point 8).
3. **Palomar Registry, GigaLean, ORCID & Google Scholar (Human Login Required):**
   - Register all 7 standalone Lean 4.35.0 packages (`HigherKRecords`, `SignedTowerMultiTier`, `UniversalBaer`, `AG35Geometry`, `Q9LogConcavityAndGames`, `RaghavanErratum`, `Erdos142Foundations`) on Palomar Registry (Point 14).
   - Claim `0thernes` on `gigalean.org` and request Palomar stub exception for `PalomarChallenge.lean` (Point 10).
   - Add `"Stephen"`, `"0thernes"`, GitHub URLs, and missing repos on ORCID, and claim Google Scholar disambiguated from GWU's Alexander Donahue (Points 19, 47).
