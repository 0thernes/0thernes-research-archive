# Forensic Source-Code Audit of OpenAI Family 159 (`openai/math` — `OAI/Combinatorics/Progressions`): Pinpointing the Exact PDF Single-Log vs. Lean Double-Log Gap

**Author:** Alexander Stephen Donahue (`Alexander S. Donahue`)  
**ORCID:** [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648)  
**Affiliation:** Independent Researcher, Spokane, Washington, USA  
**Date:** December 14, 2026  
**Audited Local Checkout:** `Z:\[Vibe Coded (AI)]\ANTIGRAVITY\openai-math-verify\` (Lean 4.34.1 + Mathlib `d13f23b7`, 4,774 `.lean` files under `OAI/Combinatorics/Progressions/`, 0 `sorry`, 0 custom `axiom`).

---

## 1. Executive Summary of the Triple-Scope Discrepancy

OpenAI's October 2026 release (`Family 159`, *Quasipolynomial Bounds for Arithmetic Progressions*) carries **three distinct mathematical scopes** across its PDF, Lean library, and Comparator contract:

1. **Accompanying PDF (`paper.pdf`, Sept 23, 2026):** Claims a **single-logarithmic quasipolynomial upper bound** $r_k(N) \le C_k N \exp(-c_k (\log N)^{\varepsilon_k})$ for all $k \ge 3$ (which would improve Green–Tao $k=4$ and Leng–Sah–Sawhney $k \ge 5$ by an entire exponential level).
2. **Comparator Statement (`lean/docs/159.md` & `ComparatorChallenges/ErdosReciprocal.lean`):** Checks ONLY the qualitative reciprocal-sum consequence (Erdős Problem #3: $\sum_{n \in A} 1/n = \infty \implies A$ contains arbitrarily long APs). As `lean/docs/159.md:L11` explicitly acknowledges: *"The paper's quantitative upper bound for the largest progression-free subset of $\{1,\dots,N\}$ is outside this statement."*
3. **Actual Machine-Checked Quantitative Theorem in Lean (`OAI/Combinatorics/Progressions/Results/Conclusions.lean:L26-39`):** Proves `manuscriptQuantitativeDensityTheorem : QuantitativeDensityTheorem` — which is a **DOUBLE-LOGARITHMIC** bound with exponent $1 + \eta > 1$, NOT single-logarithmic.

---

## 2. Exact Source-Code Proof of Where the Single-Log Claim Collapses to Double-Log

Direct line-by-line inspection of the local Lean 4.34.1 source tree pinpoints the **exact three declarations** causing the double-logarithmic ceiling:

### Step A — Target Definition (`OAI/Combinatorics/Progressions/Model.lean:L31-38`)
```lean
def QuantitativeDensityBound (k : ℕ) : Prop :=
  ∃ C c η : ℝ, 0 < C ∧ 0 < c ∧ 0 < η ∧
    ∀ N : ℕ, 3 ≤ N →
      (extremalNumber k N : ℝ) ≤
        C * N * Real.exp (-c * (Real.log (Real.log N)) ^ (1 + η))

def QuantitativeDensityTheorem : Prop :=
  ∀ k : ℕ, 3 ≤ k → QuantitativeDensityBound k
```
Note that `1 + η > 1` is mathematically nontrivial and strictly stronger than Leng–Sah–Sawhney (2024)'s $\exp(-(\log\log N)^{c_k})$ (where $c_k < 1$) and Green–Tao's $k=4$ bound $(\log N)^{-c} = \exp(-c \log\log N)$ (exponent $1$) — in fact, `1 + η > 1` is precisely the threshold needed so that $\sum_{N \ge 3} N^{-1} \exp(-c (\log\log N)^{1+\eta}) < \infty$ implies Erdős's reciprocal-sum conjecture (`reciprocalProgressionTheorem_of_quantitativeDensityTheorem`). However, it is **exponentially weaker** than the PDF's single-log $\exp(-c_k (\log N)^{\varepsilon_k})$.

### Step B — Repeated Power-Law Resource Blow-Up (`RelativePatchAmplification.lean:L69-70` & `AmplificationFinalCostGrowth.lean:L46-48`)
In `OAI/Combinatorics/Progressions/Estimates/RelativePatchAmplification.lean:L69-70`:
```lean
def RelativePatchPowerInductionRule (s n₀ stage : ℕ) (τ : ℝ) (E : ℕ) : Prop :=
  RelativePatchInductionRule s n₀ stage τ (fun p => (p + 2) ^ E) (fun p => (p + 2) ^ E)
```
At every density-amplification step $j \mapsto j + 1$, the Lean formalization feeds this power-law loss $p \mapsto (p + 2)^E$ (with $E \ge 2$, `K = E + 1 ≥ 3`) into `OAI/Combinatorics/Progressions/Estimates/AmplificationFinalCostGrowth.lean:L46-48`:
```lean
def amplificationResource (p : ℝ) (D K : ℕ) : ℕ → ℝ
  | 0 => (2 + p) ^ D
  | j + 1 => (2 + amplificationResource p D K j) ^ K
```
### Step C — Doubly-Exponential Resource Growth Forces Double-Log (`UniformRelativePatchSource.lean:L499-544`)
In `exists_subquadratic_patch_source_of_uniform_relative_lifting` (`UniformRelativePatchSource.lean:L512-525`):
- After $j$ rounds of density amplification (multiplying density by $(1-\tau)^{s+1}(1+\xi) > 1$ per round), `amplificationResource p (C + 1) (E + 1) j` grows **doubly exponentially in $j$**:
  $$\mathrm{amplificationResource}(p, C+1, E+1, j) \approx (p + 2)^{(C+1)(E+1)^j}.$$
- Consequently, inverting $\log N \gtrsim \exp(c' (E+1)^j)$ yields $j = O(\log\log N / \log(E+1))$, which `quantitative_density_of_patch_source` (`UniformRelativePatchSource.lean:L296-308`) converts into `QuantitativeDensityBound k`:
  $$r_k(N) \le C N \exp\!\big(-c (\log\log N)^{1 + \eta}\big).$$

---

## 3. Mathematical Diagnosis & Honest Verdict

- **What IS formalized in Lean (and significant for $k \ge 4$):** OpenAI's 4,774-file `OAI/Combinatorics/Progressions` tree formalizes $r_k(N) \le C N \exp(-c (\log\log N)^{1+\eta})$ ($\eta > 0$) for **every** $k \ge 3$ — strictly beating both Green–Tao's $k=4$ bound ($\exp(-c \log\log N)$) and Leng–Sah–Sawhney's $k \ge 5$ bound ($\exp(-(\log\log N)^{c_k})$ with $c_k < 1$), and implying Erdős #3.
- **What is NOT formalized in Lean (the exact PDF-vs-Lean chasm):** Achieving the PDF's single-log $\exp(-c_k(\log N)^{\varepsilon_k})$ bound is **structurally impossible** from `RelativePatchPowerInductionRule` + `amplificationResource` as formalized, because iterating $p \mapsto (p+2)^E$ ($E \ge 2$) across $j$ rounds produces doubly-exponential cost $(p+2)^{E^j}$ rather than polynomial cost $p^{O(1)}$ (which would require linear $p \mapsto C p$ resource growth per amplification round or single-round direct polynomial-loss density increment).
