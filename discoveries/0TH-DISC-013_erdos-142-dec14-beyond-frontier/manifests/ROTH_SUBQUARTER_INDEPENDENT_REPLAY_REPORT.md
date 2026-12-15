# Independent Local Lean 4.34.1 Kernel Replay & Forensic Audit of `c0ldzy17/roth-subquarter` ($r_3(N) \le N \exp(-c_s (\log N)^s)$ for All $s < 1/4$)

**Independent Verifier:** Alexander Stephen Donahue (`Alexander S. Donahue`)  
**ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)  
**Affiliation:** Independent Researcher, Spokane, Washington, USA  
**Completed At (UTC):** `2026-12-15T06:23:53+00:00`  
**Target Repository:** `https://github.com/c0ldzy17/roth-subquarter`  
**Audited Commit SHA:** `cc026e0360d8784eb2946418d7cdb51074fe3eab` (clean working tree; zero modifications to any tracked file)

---

## 1. Executive Verification Verdict: **INDEPENDENTLY VERIFIED (PASS)**

We independently cloned `c0ldzy17/roth-subquarter` at commit `cc026e0360d8784eb2946418d7cdb51074fe3eab`, fetched the pinned Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` binary cache (`8,908` `.ltar` files), compiled all **221** project modules in native Windows Lean 4.34.1 (`x86_64-w64-windows-gnu`, commit `5045d0056413266e57c625dcd7c365b10e377c52`, Release), and executed the unmodified upstream verifier `verify.py --receipt independent_replay_receipt.json` (`EXIT 0`, `573.0s`).

- **Build:** `Build completed successfully (4066 jobs)` — zero errors, zero `sorry`, zero `admit`.
- **Statement Fidelity (`checks/Claims.lean`):** Confirmed **zero-loophole** fidelity on both public targets:
  1. `R3.CheckedQuarter.all_subquarter`:
     ```lean
     ∀ s : ℝ, s < 1/4 → ∃ c : ℝ, 0 < c ∧
       ∀ᶠ N : ℕ in Filter.atTop, (rothNumberNat N : ℝ) ≤ N * Real.exp (-c * (Real.log N)^s)
     ```
  2. `R3.CheckedQuarter.sets_subquarter`:
     ```lean
     ∀ s : ℝ, s < 1/4 → ∃ c : ℝ, 0 < c ∧
       ∀ᶠ N : ℕ in Filter.atTop, ∀ A : Finset ℕ, A ⊆ Finset.Ico 1 (N+1) →
         (∀ a d : ℕ, 0 < d → a ∈ A → a+d ∈ A → a+2*d ∉ A) →
         (A.card : ℝ) ≤ N * Real.exp (-c * (Real.log N)^s)
     ```
- **Exhaustive Axiom Audit:** All **3,139** declarations across all **221** `R3` modules depend strictly on Lean's three standard axioms `["Classical.choice", "Quot.sound", "propext"]` (zero custom axioms, zero `Lean.ofReduceBool` / `native_decide`, zero `sorryAx`).
- **Independent Kernel Replay:** All **221/221** `R3` modules passed `LeanChecker.replayFromImports` cleanly.

---

## 2. Exact Cryptographic Receipt & Cross-Platform `proof_inputs_sha256` Note

```json
{
  "status": "passed",
  "completed_at_utc": "2026-12-15T06:23:53+00:00",
  "compiler": "Lean (version 4.34.1, x86_64-w64-windows-gnu, commit 5045d0056413266e57c625dcd7c365b10e377c52, Release)",
  "mathlib_revision": "d13f23b723b8a846827a245b89c10fc7d3f11612",
  "proof_inputs_sha256": "e53d312889050da77e2ffe8cf1c8c4d11664049422349d365afc1f785e5bf8ac",
  "theorem_axioms": {
    "R3.CheckedQuarter.all_subquarter": [
      "Classical.choice",
      "Quot.sound",
      "propext"
    ],
    "R3.CheckedQuarter.sets_subquarter": [
      "Classical.choice",
      "Quot.sound",
      "propext"
    ]
  },
  "audited_project_declarations": 3139,
  "replayed_project_modules": 221,
  "kernel_checker": "LeanChecker.replayFromImports"
}
```

### Forensic Resolution of the Cross-Platform `proof_inputs_sha256` Difference
Upstream `VERIFICATION.json` (generated on `arm64-apple-darwin24.6.0`, `2026-11-28T12:12:46+00:00`) reports `proof_inputs_sha256 = b995c774e93a7810a64ee0b0bcc2ee7c108e0ec034bd6485fd88eb0d8b30bc89`, whereas unmodified `verify.py` on Windows reports `e53d312889050da77e2ffe8cf1c8c4d11664049422349d365afc1f785e5bf8ac`.
Direct inspection of `verify.py:L47` (`for path in sorted(inputs):`) confirms that `WindowsPath.__lt__` sorts case-insensitively whereas `PosixPath.__lt__` sorts `path.parts` case-sensitively (`R3` before `checks`), in addition to platform line endings. Hashing our exact unmodified checkout with LF-normalized bytes sorted by `path.relative_to(ROOT).parts` reproduces:
```text
POSIX_PARTS_LF_SHA256 = b995c774e93a7810a64ee0b0bcc2ee7c108e0ec034bd6485fd88eb0d8b30bc89
MATCHES_UPSTREAM      = True
```
confirming **100% bit-exact source identity** across all 226 hashed input files (221 `R3` Lean files + `checks/Claims.lean`, `verify.py`, `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`).

---

## 3. Exact Mathematical Scope Boundary
- **Machine-Checked in Lean 4.34.1:** Unconditional `AllSubquarterBounds` ($\forall s < 1/4$, $\exists c > 0$, $r_3(N) \le N \exp(-c (\log N)^s)$ for all sufficiently large $N$), both on Mathlib's `rothNumberNat` and on literal positive-step 3-AP-free subsets of $\{1,\dots,N\}$.
- **Not Formalized in Lean:** Neither the sharper manuscript factor `ManuscriptBound` ($\exp(-C(\log\log N)^{2/3})(\log N)^{1/4}$) nor the exact endpoint `ConstantQuarterBound` ($s = 1/4$) is proved in Lean (`R3/Statements.lean` only proves `ManuscriptBound → AllSubquarterBounds`).
