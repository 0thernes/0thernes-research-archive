# Evidence & Falsification Dossier — `0TH-2026-085`

**Title:** Sharpened Exponential Bounds for 4-AP-Free Subsets of (Z/4Z)^n via Order-4 Collapsed Tensor Rank, and Exact Pure-Kernel Extremals for 3D Corners and Heis_3(F_3)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-23)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-karam-z4-exponential-and-extremals |
| Pinned Git Submodule | `repos/erdos-142-karam-z4-exponential-and-extremals` @ `bd3857391ea14c3307b5b35704a0fb45ffe0dcc1` |
| GitHub Release | https://github.com/0thernes/erdos-142-karam-z4-exponential-and-extremals/releases/tag/v1.0.0 |
| Frozen Archived PDF | `papers/0TH-2026-085_erdos-142-karam-z4-exponential-and-extremals/Donahue_2026_erdos142_karam_z4_exponential_and_extremals.pdf` |
| Frozen PDF SHA-256 | `6e6825d034ad706868058dc00b83c405858ed3ffc00a2c34b288e3ed15a6ea1c` |
| arXiv / Source Bundle SHA-256 | `1465c465508dd8793c120e3ac60e9db24a561978a48d0769ac09075a10983bcb` |
| CI Verification Run | https://github.com/0thernes/erdos-142-karam-z4-exponential-and-extremals/actions/runs/51263813109 |
| Software Heritage SWHID | `swh:1:snp:fc466a735976e33be50e35453710cbaaa6ae57e3` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib, zero-floating-point Lean 4.36.0 formalization (13 files, 6,685 lines, 397 decls / 274 theorems, 46/46 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution exit 0, AST-audited zero-float zero-ast.Div Python oracle + live sorry tamper test, 8-page 0-warning 0-overfull AMS-LaTeX monograph): (1) First Lean 4 formalization of Thomas Karam (arXiv:2612.27199, Dec 16, 2026) order-4 collapsed tensor rank rk_{T_q}(T_A) over F_2 (Lemma 2.3, Props 2.1, 2.2, 3.1, Eq. 7) PLUS two strict quantitative improvements for all n >= 1: Single-Heavy-Fiber Theorem (at_most_one_superhalf_section, sharp at n=2 with exhaustive r_4((Z/4Z)^2)=10=4+2+2+2) cutting leading constant 3 -> 5/2, and exact 83rd-power rational Chernoff at q=ceil(37n/83), t_1=37/46, t_2=1/8 proving 2*|A|*25000^n <= 5*99413^n + 50000^n (|A| <= (5/2)*3.97652^n + (1/2)*2^n < (5/2)*e^(-n/170)*4^n + (1/2)*2^n, >+17.6% decay gain vs Karam e^(-n/200), within 0.002% of continuous binary-entropy limit 3.976435); (2) Pure-kernel 3D corners (0 native_decide): universal 4|A| <= 3*8^n on (F_2^n)^3, exact c_3(F_2^1)=6, c_3(F_2^2)=48, c_3(Z/3Z)=18 (273-node BTree), and CROWN CLOSURE of open bracket c_3(Z/4Z) = 42 via Q_3-antipodal dominating-set lemma, 3-coset pigeonhole, 4-orbit symmetry reduction, and 1,032-node BTree; (3) Order-27 non-abelian Heisenberg exact closures (0 native_decide) pushing past order 24: r_3^prog(Heis_3(F_3)) = 9 (581-node BTree) and r_3^eq(Heis_3(F_3)) = 10 (380+218-node BTrees), proving strict separation 10 > 9 + algebraic heis3Aut + 0-axiom refutation that xz = y^2 is left-translation invariant; (4) Exact midpoint binomial slice-rank barrier 2^(2m) <= 2*E_{2m,m} (n=20 separation 44,521 < 2^20) & char-2 vs char-0 sigma contrast.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 13 Lean files, 6,685 lines, 397 declarations / 274 theorems, 46/46 audited headline theorems strictly in [propext, Classical.choice, Quot.sound], Ubuntu lake env leanchecker --fresh Solution & KaramZ4 exit 0)
- **Library Entry Point:** `KaramZ4.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

All 13 Lean files compile in zero-Mathlib Lean 4.36.0 with autoImplicit=false, warningAsError=true, 0 sorry, 0 admit, 0 native_decide, pass VerifyAxioms.lean (46/46 headline theorems strictly within [propext, Classical.choice, Quot.sound]) and Ubuntu leanchecker --fresh Solution (CI #51263813109 SUCCESS), and pass AST-audited zero-float zero-ast.Div Python oracle (scripts/verify_karam_z4.py --tamper-test). Self-contained cross-checks r_3(F_5^2)=6 and r_3^prog(Heis_3(F_p))>=p^2 are credited to prior archive 0TH-2026-079 and not double-counted as new. Erdos Problem #142 (), integer r_4(N), exact r_4((Z/4Z)^n) (n>=4), c_3(Z/mZ) (m>=5), and r_3^prog(Heis_3(F_5)) in [25,30] remain OPEN. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-karam-z4-exponential-and-extremals && sha256sum -c CHECKSUMS.sha256 && lake build KaramZ4 Challenge Solution VerifyAxioms && lake env leanchecker --fresh Solution && python3 scripts/verify_karam_z4.py --tamper-test
```
