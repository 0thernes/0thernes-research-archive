# 0TH-DISC-018: Erdős Problem #142 (Dec 15, 2026) — Behrend Constant 4c Record ($C_{4c} < 2.505332615$) and Infinite Odd-Cycle Family ($C_{16j+9}$) + Four 15-Decimal Shannon-Capacity Records

- **Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA; ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))
- **Canonical Mirror Repository:** `https://github.com/0thernes/erdos-142-atlas` @ `9d3610014b0aae134d8924780e56b1150e3b51b1` (Appendix V + `lab/behrend_4c_world_record/` + `lab/odd_cycle_infinite_family/` + rebuilt 10-format academic pack & `ERDOS_142_ATLAS.xml`)
- **Companion Pinned Commits:**
  - `https://github.com/0thernes/erdos-142-state-of-the-frontier` @ `c653606789abe533ca3a4b93fa6d3f520f2f6731` (`verify.py` EXIT 0, `release.py --check` 230/230)
  - `https://github.com/0thernes/erdos142-subquarter-ghost-and-spec` @ `4de8ff549990303cb072376cccc5136781bc4d69` (canonical redirect to Zenodo/SWH-archived `erdos142-subquarter-ghost-erdos160`, DOI `10.5281/zenodo.25225171`)

## Headline Verified Results

1. **Behrend Constant `4c` Improvement ($C_{4c} < 2.505332615$, $C_{\mathrm{nat}} < 2.085826309$):**
   - Exact rational certificate at $\lambda = 72{,}564{,}793 / 125{,}000{,}000 = 0.580518344$ (`n = 49152, pieces = 20, step = 22, kappa = 67/10000`), strictly improving on Alex Gu (`[Gu2026]`, `teorth/optimizationproblems` PR `#840`, $\lambda = 14{,}512{,}951 / 25{,}000{,}000 = 0.58051804$, $C_{4c} < 2.505333822^*$) by $\Delta\lambda = +3.04 \times 10^{-7}$ and $\Delta C_{4c} = -1.207 \times 10^{-6}$.
   - Zero-float Python `Fraction` certifier (`verify.py --controls` EXIT 0, `1,340` breakpoints, `3/3` adversarial tamper controls rejected).
   - Zero-Mathlib Lean 4.35.0 formalization (`11/11` audited declarations strictly constructive `[propext, Quot.sound]`, zero `Classical.choice`, zero `sorry`, zero `native_decide`; `lake env leanchecker --fresh Solution` EXIT 0).

2. **Infinite Odd-Cycle Shannon-Capacity Family ($C_{16j+9}$, $j \ge 1$) and Four 15-Decimal Records ($C_{25}, C_{41}, C_{57}, C_{73}$):**
   - Universal all-$j \ge 1$ theorem (`Solution.t1_infinite_family_cgr_beat`): for every $j \ge 1$, $k = 2j+1$, $n = 8k+1 = 16j+9$, $M_k = 4k^2 + j = (n^2 - n - 8)/16$, $\alpha(C_n^{\boxtimes 16}) \ge (M_k^4 + 6M_k^2 - 16M_k + 14) n^8 > (M_k n^2)^4$, strictly beating Codenotti–Gerace–Resta (2003) Theorem 1 across infinitely many odd cycles.
   - Four exact 15-decimal machine-checked Shannon-capacity lower bounds (`Solution.t2`..`t5`):
     - $\Theta(C_{25}) \ge 12.344900235675682$ (`p = 144`, `T3c -> T3c -> C4b`, improving on our earlier Wolfram MathWorld–cited `12.344196091426841` by `+0.000704`),
     - $\Theta(C_{41}) \ge 20.356925009821411$ (`p = 432`),
     - $\Theta(C_{57}) \ge 28.362024696562072$ (`p = 1296`),
     - $\Theta(C_{73}) \ge 36.364873243254030$ (`p = 1296`).
   - Zero-Mathlib Lean 4.35.0 (`5/5` audited theorems strictly `[propext, Classical.choice, Quot.sound]`, zero `sorry`, zero `native_decide`; `lake env leanchecker --fresh Solution` EXIT 0) + exact integer Python verifier (`verify.py --controls` EXIT 0, `2/2` tamper controls rejected).

## Honest Verification Boundary

Erdős Problem #142 remains strictly OPEN. Both manuscripts are unrefereed preprints prepared with AI assistance under human direction and review; no external DOI or peer review is claimed for these newly frozen PDFs. For `behrend_4c_world_record`, the discrete algebraic carry-exclusion lemmas, geometry/concavity checks, and 10-term `atanh` log conversion are Lean 4 kernel-checked, while the 49,152-bin rational integration and 1,340-breakpoint sensitivity sweep are verified in exact Python `Fraction` arithmetic (with the continuous Fubini/Green–Wolf measure-theoretic step prose-checked in the manuscript).

## Live Public Releases, Clean-Room Ubuntu CI & Upstream PR Receipts (2026-12-15)

- **`teorth/optimizationproblems` PR `#860` (OPEN, MERGEABLE):** `https://github.com/teorth/optimizationproblems/pull/860` (`[Don2026-4c]`, $C_{4c} < 2.505332615^*$ beating `[Gu2026]` PR `#840`, branch `0thernes:don2026-4c-2505332615@db465bc`, `check_pages.py` 0 errors; cross-linked on PR `#857` at `#issuecomment-7739241840` and CI receipt posted at `#issuecomment-7739665713`).
- **Standalone Behrend `4c` Repo (`v1.0.0`, commit `b321de3d196603a1c2f66bf276dd34514c80d6a8`):**
  - Release: `https://github.com/0thernes/erdos-142-behrend-4c-world-record/releases/tag/v1.0.0` (PDF + `arxiv_submission.tar.gz` + `VERIFICATION_RECEIPT.txt` + `CHECKSUMS.sha256`)
  - Clean-Room Ubuntu CI (PASS): `https://github.com/0thernes/erdos-142-behrend-4c-world-record/actions/runs/49571752468` (`verify.py --controls` + `lake build` + `VerifyAxioms.lean` strictly `[propext, Quot.sound]` + `leanchecker --fresh Solution`)
- **Standalone Odd-Cycle Infinite Family Repo (`v1.0.0`, commit `88d41dbb740372441c2d93c46d8670f4cb44a2aa`):**
  - Release: `https://github.com/0thernes/erdos-142-odd-cycle-infinite-family/releases/tag/v1.0.0` (PDF + `arxiv_submission.tar.gz` + `VERIFICATION_RECEIPT.txt` + `CHECKSUMS.sha256`)
  - Clean-Room Ubuntu CI (PASS): `https://github.com/0thernes/erdos-142-odd-cycle-infinite-family/actions/runs/49571792749` (`verify.py --controls` + `lake build` + `VerifyAxioms.lean` + `leanchecker --fresh Solution`)
- **Scholarly Outreach Drafts Staged in `0_0@0thernes.art` (PDF-attached, awaiting author review/send):**
  - Alex Gu (`phoenix1203@uchicago.edu`): Draft `ID=r3302007350008364123`
  - Eric Weisstein / Wolfram MathWorld (`eww@wolfram.com`): Draft `ID=r-4851901045293757957`
