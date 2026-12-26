# Evidence & Falsification Dossier — `0TH-2026-115`

**Title:** Universal All-Dimension Step-2 Cycle Expansion, Complete All-Odd-Cycle (n >= 17) D=8 Shannon Capacity Closure Beyond Hales, and Frontier Records Through C_139  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Combinatorics / Information Theory / Formal Verification  
**Version / Date:** `v1.0.2` (2026-12-26)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-shannon-all-odd-cycles-and-shifted-expansion |
| Pinned Git Submodule | `repos/erdos-142-shannon-all-odd-cycles-and-shifted-expansion` @ `2fb28eabe9a65a0f2567c2192ac345ab1ad4a0c0` |
| GitHub Release | https://github.com/0thernes/erdos-142-shannon-all-odd-cycles-and-shifted-expansion/releases/tag/v1.0.2 |
| Frozen Archived PDF | `papers/0TH-2026-115_erdos-142-shannon-all-odd-cycles-and-shifted-expansion/Donahue_2026_shannon_all_odd_cycles_shifted_expansion.pdf` |
| Frozen PDF SHA-256 | `1d7c9787b2294b247bd92056bc1f0c928dd6f4330f601bb286361da81168640f` |
| arXiv / Source Bundle SHA-256 | `b698f567e94f20392b6ca5789b869e2d207047f83171a3ae58174902d232dcf4` |
| CI Verification Run | https://github.com/0thernes/erdos-142-shannon-all-odd-cycles-and-shifted-expansion/actions/runs/51982368984 |
| Software Heritage SWHID | `swh:1:snp:7e2faae3832218b8510b33411e9778ec2d7ddf15` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | None claimed |

## Core Result

Zero-Mathlib Lean 4.36.0 monograph (Ubuntu CI #51982368984 SUCCESS, leanchecker --fresh PASS, SWHID swh:1:snp:7e2faae3832218b8510b33411e9778ec2d7ddf15, 7-page 0-warning Tectonic AMS-LaTeX PDF + clean-room arXiv tarball) proving: (1) universal all-dimension step-2 cycle expansion alpha(C_{n+2}^{box D}) >= ceil(K*(n+2)^D/n^D) and all-even-step monotonicity for all n >= 5, D >= 0; (2) complete all-odd-cycle (n >= 17, all 8 odd mod-16 classes) D=8 Hales closure strictly beating (m^2 + floor(m/2))^4 via a single degree-7 positive-coefficient polynomial in k = q - 4; (3) exact pair-block weight formula W_n(z) in {n+5, n+4} for all odd n >= 5 and constructive shifted D=8 lifts yielding exact ties on C_23 = 274,626,751 and C_27 = 1,002,840,214 (shift (0,0,4,0)) and a strict win on C_31 = 3,059,459,305 (shift (0,2,0,0)), achieving 28 strict wins / 4 ties / 0 losses over Mustafa Ahmed v1.0.0 across C_21..C_83 (incl. C_67 = 1,537,771,086,606 and C_83 = 8,582,122,512,343), upgrading C_115..C_127 above Hales, and extending certified records through C_139 = 536,202,218,595,580 (Theta >= 69.369102532914).

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Lean 4.36.0 (zero Mathlib, autoImplicit = false, warningAsError = true, 6 Lean proof files + Challenge.lean, 25/25 audited declarations strictly within [propext, Classical.choice, Quot.sound], zero sorry, zero admit, zero native_decide, Ubuntu CI #51982368984 SUCCESS passing lake build + VerifyAxioms + lake env leanchecker --fresh ShannonAllOdd & Solution + AST zero-float zero-ast.Div Python oracle with 8/8 negative controls & live Lean tamper rejection + 26/26 sha256sum -c CHECKSUMS.sha256)
- **Library Entry Point:** `lean/ShannonAllOdd.lean`
- **Primary Axiom Audit Script:** `lean/VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Machine-checked in zero-Mathlib Lean 4.36.0 (autoImplicit=false, warningAsError=true, zero sorry, zero native_decide, 25/25 audited theorems strictly within [propext, Classical.choice, Quot.sound]) with Ubuntu CI #51982368984 SUCCESS, independent leanchecker --fresh PASS, AST zero-float zero-ast.Div Python oracle (8/8 negative controls + live Lean tamper rejection), and full Software Heritage snapshot swh:1:snp:7e2faae3832218b8510b33411e9778ec2d7ddf15 (doi: null). Scope boundaries: exact Shannon capacity Theta(C_n) for all odd n >= 7, Polak-Schrijver's external D=4 C_7 record (108^(1/4)), and Erdos Problem #142 ($10,000) remain OPEN WORLDWIDE; formal negative control control_c15_hales_parent_below_hales proves C_15 lift from C_13 Hales yields 7,268,448 < 7,311,616. Not peer reviewed; AI assistance disclosed.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos-142-shannon-all-odd-cycles-and-shifted-expansion && sha256sum -c CHECKSUMS.sha256 && (cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean && lake env leanchecker --fresh ShannonAllOdd && lake env leanchecker --fresh Solution) && python3 scripts/verify_shannon_all_odd.py
```
