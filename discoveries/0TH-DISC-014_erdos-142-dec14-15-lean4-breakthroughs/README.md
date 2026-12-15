# 0TH-DISC-014 — Erdős Problem #142: Seven Beyond-the-Frontier Standalone Lean 4 Breakthroughs (December 14–15, 2026)

- **Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)
- **ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)
- **Affiliation:** Independent Researcher, Spokane, Washington, USA
- **GitHub / Contact:** `https://github.com/0thernes` · `0_0@0thernes.art` · `https://0thernes.art`
- **Licenses:** Code & Lean 4 formalizations `Apache-2.0`; Manuscripts & documentation `CC-BY-4.0`.
- **Canonical Pinned Commits (Pushed to `main`):**
  - `0thernes/erdos-142-atlas@96ee855d3938878d963add52970ccd7e561585ce`
  - `0thernes/erdos-142-ten-frontiers@1e5df2f8fc74ceb63e9d85d3943672d7826fb252`
  - `0thernes/erdos-142-frontier-dossier@d718c4f8ca16cd031e6dbcd018d8142ad5f70c1e`
  - `0thernes/erdos-142-state-of-the-frontier@e1402c85449f60fc7ad741321a3b97ef4a2fc124`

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

## Honest Verification Boundaries & AI Disclosure

- None of these manuscripts has undergone external peer review, and the asymptotic formula sought in Erdős Problem #142 remains open.
- Research, code generation, proof engineering, and typesetting were assisted by autonomous AI systems under human mathematical oversight; every Lean 4 theorem was kernel-checked with zero `sorry`, zero `native_decide`, and strictly standard Lean axioms, and every numerical/combinatorial certificate was independently verified by standalone Python or Rust programs.
