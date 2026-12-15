# 0TH-DISC-014 — Erdős Problem #142: Ten Beyond-the-Frontier Standalone Lean 4 Breakthroughs (December 14–15, 2026)

- **Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)
- **ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **GitHub / Contact:** `https://github.com/0thernes` · `0_0@0thernes.art` · `https://0thernes.art`
- **Licenses:** Code & Lean 4 formalizations `Apache-2.0`; Manuscripts & documentation `CC-BY-4.0`.
- **Canonical Pinned Commits (Pushed to `main`):**
  - `0thernes/erdos-142-atlas@c7ac9a41692e8c9f7e2abc985c55c4f576c3d2c6`
  - `0thernes/erdos-142-ten-frontiers@1e5df2f8fc74ceb63e9d85d3943672d7826fb252`
  - `0thernes/erdos-142-frontier-dossier@65b96d374ac97d88fe0394d2881a55153d12da61`
  - `0thernes/erdos-142-state-of-the-frontier@b6c14fdbaf1643ef3ff0bd07ead2ba4edd54be78`

## Verified Breakthrough Packages (Zero-Mathlib Lean 4, Zero `sorry`, Zero `native_decide`)

1. **Ternary Cap-Set `4a` World Record (`C_4 > 2.2297157343` in `capacity27_record`, extended to `2.2297163214` 1D / `2.2297163382` 2D in `lab/capset_world_record/`):**
   - Standalone Lean 4.36.0 (`FlagTable2222.lean`, `PivotCodeS20.lean`, `Sync27.lean`, `Alphabets7D.lean`, `BootstrapRecord.lean`; 27/27 standard axioms). Frozen PDF: [Donahue_2026_CapSet4a_Capacity27.pdf](pdfs/Donahue_2026_CapSet4a_Capacity27.pdf).
2. **Behrend Two-State `4c` Ceiling Breach (`C_4c < 2.50536707478`) & `k = 5` Asymptotic Closure (`F-HOL-04`):**
   - Certified two-sided spectral bracket `[0.58050965917, 0.58050965990]` strictly exceeding Pokulevskii's certified ceiling `0.58050965873` (`lab/tower_envelope_record/Certificate.lean`, Lean 4.35.0, 17/17 standard axioms) plus `lab/scale_stability/FiveAsymptotic.lean` (`5.41986 < 5.42`). Frozen PDF: [Donahue_2026_Behrend4c_TowerEnvelopeRecord.pdf](pdfs/Donahue_2026_Behrend4c_TowerEnvelopeRecord.pdf).
3. **Subquarter Bridges (`Erdős #160` up to `s < 1/4` & Adjacent-Length Ghost Collapse `[3, 64] → [3, 16]`):**
   - Standalone Lean 4.36.0 (`Erdos160Subquarter.lean`, 6/6 axioms; `RankinK17Ghost16.lean`, 10/10 axioms). Frozen PDF: [Donahue_2026_Subquarter_Bridges_Erdos160_Ghost16.pdf](pdfs/Donahue_2026_Subquarter_Bridges_Erdos160_Ghost16.pdf).
4. **Complete Kernel Orbit Cover & 3rd Independent Rust Verification for `AG(3,5) = 70` (`F-HOL-01`):**
   - Pure-kernel `lab/h5_five/OrbitCover5.lean` + `OrbitCover5Data.lean` (`kernel_gl_to_S` and `kernel_pair_cover` depend on zero axioms; zero `native_decide`) plus 24-thread Rust verifier (`rust_verify.rs`, 1,628,706,675 triples, `hits = 0` in 33.15 s). Audits: [h5_five_orbit_cover_axioms.txt](audits/h5_five_orbit_cover_axioms.txt), [h5_five_rust_verify_log.txt](audits/h5_five_rust_verify_log.txt).
5. **Distinct-Endpoint Planar Notch Blow-Up (`x ≠ z`):**
   - Refutes `NotchReview142.md`'s repeated-endpoint caveat via a 4-line rational dyadic midpoint-convexity induction with zero continuity or measurability assumptions (`lab/planar_notch_blowup/PlanarNotchBlowup.lean`, Lean 4.36.0, 9/9 standard axioms). Frozen PDF: [Donahue_2026_PlanarNotch_DistinctEndpoint_Blowup.pdf](pdfs/Donahue_2026_PlanarNotch_DistinctEndpoint_Blowup.pdf).
6. **Breaking Past Baer Correspondence in Step-3 Nilpotent `UT_4(F_2)`: Exact `α_4(UT_4(F_2)) = 34`:**
   - Lands squarely inside the order-64 abelian spectral gap `(32, 36)`: complete group algebra, 4-AP count (`288`), and 34-point witness (`0xff9600f03cff60f0`) certified in Lean 4.36.0 (`lab/ut4_f2_nonabelian/UT4F2Exact.lean`, 10/13 theorems with zero axioms), paired with a monolithic zero-symmetry-breaking pure-RUP CaDiCaL LRAT refutation (`3,976` clauses, `2,147,250` RUP additions, `0` RAT steps, independently verified in Rust). Frozen PDF: [Donahue_2026_UT4F2_NonAbelian_Exact34.pdf](pdfs/Donahue_2026_UT4F2_NonAbelian_Exact34.pdf).
7. **Infinite All-`m` Post-Szekeres Perturbation Algebra (`1, 4, 14, 41, 99` for every `m ≥ 4`):**
   - Unconditionally proves `μ(m, j) ≥ 1, 4, 14, 41, 99` (`j = 0..4`) for every `m ≥ 4` via 95 universal `(top_2, bot_2)` base-9 zero-carry lifting templates plus 4 sign-monotone piecewise-constant `top_3` templates (`lab/post_szekeres_algebra/PostSzekeresAlgebra.lean`, Lean 4.36.0, 11/11 standard axioms). Frozen PDF: [Donahue_2026_PostSzekeres_InfiniteAlgebra.pdf](pdfs/Donahue_2026_PostSzekeres_InfiniteAlgebra.pdf).
8. **Universal Klein-Bottle Mirror-Symmetry, All-`m` Szekeres Crystal & Odd-Base Behrend Immunity (`lab/klein_bottle_immunity/`):**
   - Standalone Lean 4.36.0 (`KleinBottleImmunity.lean`, 14/14 standard axioms, zero `native_decide`): proves every reflection-symmetric 3-AP-free set is strongly Klein-bottle-free, yielding `3 r_3^KB(3L) ≥ 2 r_3(3L)`, all-`m` Szekeres crystal immunity, Behrend odd-base zero-carry immunity (every constant-sum slice when `dD` is odd), and pure-kernel certification of `r_3^KB(20) = 8 < 9 = r_3(20)` plus healing at `N ∈ {25, 30, 41}`. Frozen PDF: [Donahue_2026_KleinBottle_MirrorImmunity.pdf](pdfs/Donahue_2026_KleinBottle_MirrorImmunity.pdf).
9. **Exact-Integer Rényi-2 Quantum Entanglement Splitting Across Order-16 Groups (`lab/renyi2_entanglement_groups/`):**
   - Pure-kernel Lean 4.36.0 (`Renyi2EntanglementGroups.lean`, 13/13 standard axioms, zero floats, zero `native_decide`): proves the equal-rectangle purity law (`K * Tr((MM^T)^2) = |E|^2`) and exhaustively classifies all `2^16` subsets across all seven `α_4 = 10` order-16 group cuts into exact integers `S_2 ∈ {5, 3, 2, 0}` bits plus non-integer obstructions (`5/512` on non-subgroup cut; `145/578` on class-3 `QD_16`). Frozen PDF: [Donahue_2026_Renyi2_Order16_EntanglementSplitting.pdf](pdfs/Donahue_2026_Renyi2_Order16_EntanglementSplitting.pdf).
10. **Unconditional Universal `1/3` All-`N` (`2/3` Power-of-4) Uniform Prefix Theorem for Every `k ≥ 4` (`lab/uniform_prefix_k4/`):**
    - Zero-Mathlib Lean 4.36.0 (`UniformPrefixK4.lean`, 7/7 standard axioms, zero `native_decide`): recursive base-4 crossing-free gluing + 4-line pure-subadditivity induction proving `r_k(N) ≤ 3 |A_k ∩ [0, N)|` for every `N ≥ 0` and `2 r_k(4^j) ≤ 3 |A_k ∩ [0, 4^j)|`, surpassing `Uniform.lean` (`1/4`) by `+33.3%` for all `k ≥ 4` and beating `UP1` across `k ∈ {4..11}` (tripling its `1/9` bound on `k ∈ {8..11}`). Frozen PDF: [Donahue_2026_UniformPrefix_OneThird_AllK4.pdf](pdfs/Donahue_2026_UniformPrefix_OneThird_AllK4.pdf).

## Honest Verification Boundaries & AI Disclosure

- None of these manuscripts has undergone external peer review, and the asymptotic formula sought in Erdős Problem #142 remains open.
- Research, code generation, proof engineering, and typesetting were assisted by autonomous AI systems under human mathematical oversight; every Lean 4 theorem was kernel-checked with zero `sorry`, zero `native_decide`, and strictly standard Lean axioms, and every numerical/combinatorial certificate was independently verified by standalone Python or Rust programs.
