# Technical Outreach & Submission Notes — Erdős Problem #142 (December 14, 2026)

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

## 2. Note to A. Raghavan (cc: Terence Tao / Kelley–Meka Formalizers) — Localized Erratum & Repair for Theorem 4.9 of `arXiv:2603.27045v3`

**Subject:** Localized translational erratum and exact symmetrized repair for Theorem 4.9 of `arXiv:2603.27045v3` (with Lean 4 verification)

Dear Dr. Raghavan,

While auditing the almost-periodicity step of your preprint *Quantitative bounds for sets without three-term arithmetic progressions* (`arXiv:2603.27045v3`), I noticed a small localized translational omission in the literal statement of Theorem 4.9, which has a clean one-line repair that leaves all downstream parameters and the main theorem completely intact:

- **Literal counterexample:** On $G = \mathbb{Z}/3\mathbb{Z}$, set $A = M = L = \{0\}$ and $S = \{1\}$. Then $|A + S| = 1 = |A|$ (doubling $K = 1$, density $\eta = 1$) and $f := \mathbf{1}_A * \mathbf{1}_M * \mathbf{1}_L = \mathbf{1}_{\{0\}}$. Every nonempty subset $X \subseteq S$ is forced to be $X = \{1\}$, whose unbalanced one-sided convolution $(\mu_X^{*1} * f)(0) = 0$ while $f(0) = 1$, violating the asserted $L^\infty$ approximation for $q = 1, \varepsilon = 1/2$ with error $1 > 1/2$.
- **Exact repair:** Replacing the unbalanced power $\mu_X^{*q}$ by the symmetric difference-of-shifts convolution power $(\mu_X * \mu_{-X})^{*q}$ restores exact invariance $(\mu_X * \mu_{-X})^{*q} * f = f$ for all $q \in \mathbb{N}$ by cancelling arbitrary coset shifts, without changing the Fourier/Croot–Sisask sampling budgets or asymptotic constants.
- **Verification:** Both the literal counterexample, the exact symmetrized repair, and the cleared-denominator numerical/sharpness budgets ($q = 8$ failing vs. $q = 9$ succeeding) are packaged in a standalone, Mathlib-free Lean 4.35.0 module `RaghavanErratum` passing 5/5 operational independent Lean 4 kernels with zero `Classical.choice`, accompanied by a 2-page technical note.

Please let me know if you would like a copy of the PDF and Lean repository for the next revision of `arXiv:2603.27045`.

Best regards,  
Alexander Stephen Donahue  
ORCID: `0009-0006-8168-9648`

---

## 3. Note to L. Sabatini, J. Bronder (`Aargau`), and C. Elsholtz — Universal Class-2 Baer Rigidity (All $k \ge 3$) & Concrete $\mathrm{AG}(3,5)$ Flag Realization

**Subject:** Zero-Mathlib Lean 4 formalizations: Universal class-2 Baer $k$-AP rigidity (all $k \ge 3$) and complete concrete realization of the $\mathrm{AG}(3,5)$ 54-blocker flag certificate

Dear colleagues,

Following recent work on class-2 nilpotent groups (`arXiv:2611.14464`) and $\mathrm{AG}(3,5)$ line-free sets (`Aargau/r5-f5-3-upper-bound`, Elsholtz–Fu–Füredi–Kovács–Proske–Sauermann–Verstraete), I wanted to share two new standalone, Mathlib-free Lean 4.35.0 formalizations verified across 5 independent kernels:

1. **`UniversalBaer` (990 LOC, zero `Classical.choice`):** Extends the class-2 Baer correspondence from $3$-APs to **every** length $k \ge 3$ and **every** nilpotency class-2 group $G$ with a 2-divisible central commutator subgroup, proving pointwise identity $a \circ (d \cdot h(a,d)^{-1})^{\circ j} = a d^j$ and hence $r_k(H_n) = r_k((\mathbb{Z}/n\mathbb{Z})^3)$ for every odd $n \ge 3$ and every $k \ge 3$ (plus an explicit $H_2$ counterexample showing odd order is necessary).
2. **`AG35Geometry` (2,287 LOC):** Eliminates every abstract incidence axiom from `Pencil54.lean` directly on concrete indicator functions $B : \mathbb{F}_5^3 \to \mathrm{Bool}$, machine-checking Brouwer–Schrijver $|Q| \ge 9$ in $\mathrm{AG}(2,5)$ (with sharpness witness), the 3D line-pencil partition across all 775 lines, the exact 4,650-flag balance identity, and the crown theorem forcing one of the four parallel-class profiles $(9,9,9,9,18)$, $(9,9,9,10,17)$, $(9,9,9,11,16)$, or $(9,9,10,10,16)$ (leaving only the LRAT/DRAT proof-trace certification of those 4 finite profiles open).

Happy to share the preprints and Lean packages directly.

Best regards,  
Alexander Stephen Donahue  
ORCID: `0009-0006-8168-9648`

---

## 4. Archival Deposit Checklist (Human Execution — Zenodo / arXiv / Palomar / Software Heritage)

All 5 preprints have camera-ready PDFs, clean `arxiv_submission.tar.gz` archives, and `CHECKSUMS.sha256` manifests; all 6 Lean 4.35.0 packages have `Challenge.lean`, `Solution.lean`, `NonVacuity.lean`, `VerifyAxioms.lean`, `comparator.json`, and `formalization.yaml`:

1. **Zenodo / arXiv:** Upload each `dist/arxiv_submission.tar.gz` and frozen `dist/*.pdf` with dual licenses (`Apache-2.0` code / `CC-BY-4.0` paper), ORCID `0009-0006-8168-9648`, affiliation `Independent Researcher, Spokane, Washington, USA`, and transparent AI-assistance disclosure.
2. **Palomar Registry:** Register `HigherKRecords`, `SignedTowerMultiTier`, `UniversalBaer`, `AG35Geometry`, `Q9LogConcavityAndGames`, and `RaghavanErratum` once pushed to public GitHub commits (each passes `lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`).
3. **Software Heritage (SWHID):** Trigger Save Code Now on the tagged GitHub commits after pushing, and record the resulting live SWHIDs and DOIs in `0thernes-research-archive`.
