# `0TH-DISC-058` — End-to-End 6-Kernel Lean 4.35 + Mathlib Four-Region Row-Memory Behrend–Roth World Record ($r_3(N) \ge N \cdot 2^{-2.505332611\sqrt{\log_2 N}}$)

- **Author:** Alexander Stephen Donahue (`0_0@0thernes.art`) — Independent Researcher, Spokane, Washington, USA
- **ORCID:** [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648)
- **Date:** December 15, 2026
- **Source Repository:** [`https://github.com/0thernes/erdos-142-atlas`](https://github.com/0thernes/erdos-142-atlas) (`main` @ `73577b9beafc6478c697592a27cc4ff2bc8fd26e`, source commit `beb6fd87201a7b2cfbfaed1db86d47814e631663`, `lab/omni_end_to_end_row_memory_behrend_2505332611/`)
- **Companion Sync:** [`erdos-142-state-of-the-frontier`](https://github.com/0thernes/erdos-142-state-of-the-frontier) (`main` @ `648e80e4bbc396a17b82f4f00bc75883adb66306`), [`erdos-142-frontier-dossier`](https://github.com/0thernes/erdos-142-frontier-dossier) (`main` @ `f5c81d65ef29a679e93bf723b8fc331679e71ce0`)
- **Status:** Unrefereed AI-assisted independent research preprint & multi-kernel machine-checked Lean 4 formalization. **Erdős Problem #142 remains OPEN.**

---

## Headline Machine-Checked Theorems (`RowMemoryBehrend`, Lean `v4.35.0` + Mathlib `v4.35.0`)

Formalized **100% end-to-end inside Lean 4.35.0 + Mathlib** across `37` `.lean` files (`14,905` lines, `autoImplicit = false`, `relaxedAutoImplicit = false`, zero `sorry`, zero `admit`, zero custom axioms, zero `native_decide`/`bv_decide`, zero monolithic `import Mathlib`, `23/23` audited declarations strictly within `[propext, Classical.choice, Quot.sound]`) directly against verbatim Mathlib definitions (`rothNumberNat`, `ThreeAPFree`, `Finset.Icc`, `ZMod`):

1. **Base-2 Verbatim Mathlib `rothNumberNat` World Record (`behrend_row_memory_rothNumberNat`, `behrend_row_memory_Icc_ThreeAPFree`):**
   $$r_3(N) \ge N \cdot 2^{-2.505332611\sqrt{\log_2 N}} \quad \text{for all sufficiently large } N,$$
   strictly surpassing `0TH-DISC-018` (`2.505332615*` Python), Alex Gu PR `#840` (`2.505333822*` Python), `0TH-DISC-019` (`SignedTowerBehrend`, `2.5053376` Lean), `ZachL111` (`2.5053379476`), and `dhrstrijker` (`2.50735` Lean).
2. **Natural-Log Bound (`behrend_row_memory_natLog`):**
   $$r_3(N) \ge N \cdot \exp\!\bigl(-2.085826218\sqrt{\log N}\bigr) \quad \text{for all sufficiently large } N.$$
3. **Odd-Modulus $(\mathbb{Z}/m\mathbb{Z})^n$ Bound (`behrend_row_memory_odd_modulus`):**
   For every odd integer $m \ge 3$ and all sufficiently large $n$, $(\mathbb{Z}/m\mathbb{Z})^n$ admits a $3$-AP-free subset of size at least $(0.58051834\,m)^n$.

## 6/6 Operational Lean 4.35.0 Multi-Kernel Audit (`receipts/MULTI_KERNEL_AUDIT.json`)

Exporting all 23 declarations of `RowMemoryBehrend.VerifyAxioms` via `leanexport` produced a `403.8 MB` (`7,680,490`-line, `44,107`-declaration) full Mathlib + 24-module pure-kernel certificate proof closure (SHA-256 `e5da78b533608d6d118a2db9c9005c9e416e94f85a71b4fd11b3a7b9a6d53cd8`), verified **6/6 PASS** across all six operational Lean `v4.35.0` kernels (with companion 6/6 PASS audits on `lab/behrend_4c_world_record/lean` and `lab/odd_cycle_infinite_family/lean`):

1. `lean.exe` (`VerifyAxioms`): **PASS** (`9.44s`, `23/23` declarations strictly `[propext, Classical.choice, Quot.sound]`, `5/5` verbatim Mathlib fidelity pins).
2. `leanchecker.exe`: **PASS** (`36/36` submodules `rc=0`, `1,206.26s` total).
3. `leanchecker-paranoid.exe`: **PASS** (`36/36` submodules `rc=0`, `1,506.38s` total).
4. `con-leche.exe --verified --jobs=2`: **PASS** (`44,107` declarations accepted, `729.85s`).
5. `con-ron.exe --verified --jobs=2`: **PASS** (`44,107` declarations accepted, `367.17s`).
6. `nanoda_bin.exe` (Rust, strict `permitted_axioms = ["propext", "Classical.choice", "Quot.sound"]`): **PASS** (`46,018` declarations checked with `0` typechecker errors, `1,259.46s`).
- *Honest Windows Probe:* `lean4lean.exe` fails on Windows elan `v4.35.0` across all three projects with an upstream `.olean` `incompatible header` error.

## Honest Epistemic Boundary

- **Erdős Problem #142 remains strictly OPEN.**
- Asymptotic thresholds $N_0$ are non-explicit existence bounds.
- Companion Python-assisted certificates (`0TH-DISC-051` at `2.505332603*` and `0TH-DISC-053` / `behrend_4c_signed_asymmetric` at `2.505332346*`) attain tighter numerical exponents via zero-Mathlib Lean algebraic checks + external Python witnesses without yet formalizing the full Haar-measure transfer to Mathlib `rothNumberNat` end-to-end in Lean 4; `0TH-DISC-058` (`RowMemoryBehrend`) holds the **#1 worldwide end-to-end Lean 4 + Mathlib + 6-kernel** formalization record (`2.505332611` / `2.085826218` / `0.58051834 m`).
- AI assistance is transparently disclosed, the manuscript is unrefereed, and no external DOI is claimed for the newly frozen PDF.
