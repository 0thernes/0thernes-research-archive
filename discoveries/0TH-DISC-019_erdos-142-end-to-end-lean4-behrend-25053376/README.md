# `0TH-DISC-019` — End-to-End Lean 4 + Mathlib Behrend–Roth World Record ($r_3(N) \ge N \cdot 2^{-2.5053376\sqrt{\log_2 N}}$) & Multi-Kernel / Literature Audit Closures

- **Author:** Alexander Stephen Donahue (`0_0@0thernes.art`) — Independent Researcher, Spokane, Washington, USA
- **ORCID:** [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648)
- **Date:** December 15, 2026
- **Source Repository:** [`https://github.com/0thernes/erdos-142-atlas`](https://github.com/0thernes/erdos-142-atlas) (`main` @ `e0200d967bded6bac1b1ef0f9649d813cf3a6b33`, source commit `8d5aa1355a09726d8a9898aa794dec469a320e18`, `lab/omni_end_to_end_behrend_25053376/`)
- **Companion Sync:** [`erdos-142-state-of-the-frontier`](https://github.com/0thernes/erdos-142-state-of-the-frontier) (`main` @ `cd3f81985f097ab98ec2c9a31eb94d14e75ea21f`), [`erdos-142-frontier-dossier`](https://github.com/0thernes/erdos-142-frontier-dossier) (`main` @ `cb86854a1da7daf6e359b4128ea9b7623052d193`)
- **Status:** Unrefereed AI-assisted independent research preprint & machine-checked Lean 4 formalization. **Erdős Problem #142 remains OPEN.**

---

## Headline Machine-Checked Theorems (`SignedTowerBehrend`, Lean `v4.34.1` + Mathlib `d13f23b7`)

Formalized **100% end-to-end inside Lean 4 + Mathlib** across `14` `.lean` files (`5,694` lines, `autoImplicit = false`, `relaxedAutoImplicit = false`, `8,938/8,938` Lake build jobs GREEN, zero `sorry`, zero `admit`, zero custom axioms, zero `native_decide`/`bv_decide`, `18/18` audited public declarations strictly within `[propext, Classical.choice, Quot.sound]`) directly against verbatim Mathlib definitions (`rothNumberNat`, `ThreeAPFree`, `Finset.Icc`, `ZMod`):

1. **Base-2 Verbatim Mathlib `rothNumberNat` World Record (`behrend_signed_tower_rothNumberNat`, `behrend_signed_tower_Icc_ThreeAPFree`):**
   $$r_3(N) \ge N \cdot 2^{-2.5053376\sqrt{\log_2 N}} \quad \text{for all sufficiently large } N,$$
   strictly surpassing both the prior leading end-to-end Lean 4 formalization (`dhrstrijker`, $C_2 = 2.50735$, formally certified via `beats_strijker_250735` / `beats_strijker_250735_asymptotic`) and the prior Python-certified $M = 32{,}000$ signed-displacement record (`ZachL111`, $C_2 = 2.5053379476$, certified via `beats_zachl111_25053379476`).
2. **Natural-Log Bound (`behrend_signed_tower_natLog`):**
   $$r_3(N) \ge N \cdot \exp\!\bigl(-2.0858304\sqrt{\log N}\bigr) \quad \text{for all sufficiently large } N.$$
3. **Odd-Modulus $(\mathbb{Z}/m\mathbb{Z})^n$ Bound (`behrend_signed_tower_odd_modulus`):**
   For every odd integer $m \ge 3$ and all sufficiently large $n$, $(\mathbb{Z}/m\mathbb{Z})^n$ admits a $3$-AP-free subset of size at least $(0.580517\,m)^n$ (improving Strijker's Lean base $0.58002\,m$).

## Four Proof-Architectural Advances

1. **Seam-free shifted torus coordinates** ($X = Y + 1/10 \in (0,1)$, $\mathrm{reflTail}(u)_j = \operatorname{fract}(4/5 - 2 u_j)$) eliminating modular wraparound seams.
2. **Compactness-free Lemma 4 (`exists_trimTower_potential_family`)** via direct structural induction on $d$ with explicit $(\eta_d, c_d, M_d, F_d)$ — zero topology, zero compactness.
3. **Explicit linear margin stability (`volume_inTower_sdiff_inTrimTower_le`)** proving $\operatorname{vol}(S_{d+1} \setminus S_{d+1,\delta}) \le 7(d+1)\delta$ — zero Dominated Convergence Theorem.
4. **Derivative-free integral chord-error (`prim_chord_error`) + sharp four-regime curvature $\max \kappa \approx 0.7824 < 4/5$** ($6.25\times$ tighter than prior factor $5$), enabling `32,776` pure-kernel `decide` inequalities over a compact $M = 8192 = 2^{13}$ balanced binary tree (`NTree`) with zero `Nat.gcd` and zero `native_decide`.

## Independent Verification & Audit Closures Archived Here

- **Frozen Manuscript (`pdfs/Donahue_2026_EndToEnd_Lean4_Behrend_25053376.pdf`):** 6-page zero-overfull AMS-LaTeX preprint (every page visually inspected).
- **Lean Axiom Footprint (`audits/SignedTowerBehrend_AXIOMS.txt`):** Verbatim `#print axioms` output across all `18/18` audited public declarations (`[propext, Classical.choice, Quot.sound]`).
- **Zero-Float Python Replay (`receipts/oracle_receipt.json`):** Independent `fractions.Fraction` verification of `witness_8192.json` (`witness_sha256: 1b74e17a03b94ed97c59d108ea0c5c4a003704fb6ad5cce9a3e7d9b556a44827`), `16,384` table checks, `10,994` inactive + `5,398` active inequalities, and exact Taylor log bounds (`"status": "PASS"`).
- **5-Kernel Zero-Mathlib Audit (`receipts/five_kernel_audit_zero_mathlib.json`):** `5/5` operational independent Lean kernels (`lean`, `leanchecker-paranoid`, `con-leche`, `con-ron`, `nanoda_bin` checking `8,709` exported declarations, `0` errors) on `0TH-DISC-015` zero-Mathlib Breakthroughs II, IV, and V.
- **Software Heritage Receipts (`receipts/swh_save_receipts_dec15.json`):** 4/4 HTTP 200 Save Code Now receipts across all four canonical Erdős #142 repositories.
- **Global Literature Errata & Live Registry Closures (`erdos-142-atlas@8d5aa135` Appendix V.4):** Local full build of `YaelDillies/apap` `APAP.FiniteField` (`7,170/7,170` jobs) confirms `APAP.FiniteField.ff` carries zero `sorryAx` taint (`[propext, Classical.choice, Quot.sound]`) despite 14 latent `sorry`-backed `@[positivity]` extensions; live verification confirmed `CubeJerry/open-math-agents` (`261416a2`), `cairn-commons.com` (`C-58`), `prove2.me`, `theoremradar.com` (`0thernes` `PALOMAR-2026-12-07-000031` LIVE VERIFIED across all 4 papers), `ulam.ai`, and `projectforty2.ai`.

## Honest Epistemic Boundary

- **Erdős Problem #142 remains strictly OPEN.**
- The asymptotic thresholds $N_0$ in `behrend_signed_tower_rothNumberNat`, `behrend_signed_tower_natLog`, and `behrend_signed_tower_odd_modulus` are non-explicit existence bounds (as in Green–Wolf 2010 and Strijker 2026).
- Our companion exact-rational Python four-region cone-tower certificate (`0TH-DISC-018`, `behrend_4c_world_record`, $C_{4c} < 2.505332615$) achieves a tighter numerical exponent without yet formalizing the full Haar-measure transfer to Mathlib `rothNumberNat` end-to-end in Lean 4; `0TH-DISC-019` (`SignedTowerBehrend`) sets the #1 worldwide **end-to-end Lean 4 + Mathlib** formalization record (`2.5053376`).
- AI coding and proof-engineering assistants were used during authoring and formalization; every Lean theorem was kernel-checked from source and independently corroborated. No external peer review or external DOI is claimed for this newly frozen PDF.
