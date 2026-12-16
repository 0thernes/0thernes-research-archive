# Evidence & Falsification Dossier — `0TH-2026-049`

**Title:** Sharp Quadruple-Sphere Direct 4-AP-Free Sets, Explicit Deterministic Sub-3/5 Upper Bounds for Erdos Problem #160, and the All-Prime Cubic-Norm ABBA Obstruction in Zero-Mathlib Lean 4  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, WA, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Domain:** Additive Combinatorics / Chromatic Number / Formal Verification  
**Version / Date:** `v1.0.0` (2026-12-15)  
**Status:** Research preprint (not peer reviewed; AI-assisted under human direction)

## Cryptographic Identity & Provenance

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos142-erdos160-upper-direct4ap |
| Pinned Git Submodule | `repos/erdos142-erdos160-upper-direct4ap` @ `1330c4c7952cf0501808457492aa514f5d0b4e10` |
| GitHub Release | https://github.com/0thernes/erdos142-erdos160-upper-direct4ap/releases/tag/v1.0.2 |
| Frozen Archived PDF | `papers/0TH-2026-049_erdos142-erdos160-upper-direct4ap/QuadSphere_4AP_Erdos160_Sub35.pdf` |
| Frozen PDF SHA-256 | `fcf24e78a2f105e6d8f3af1bb0bfb40cb71242a44405a061445ab25c5916b01e` |
| arXiv / Source Bundle SHA-256 | `3cbfbb4bf356ef1253545a53639534da51fcab109aec42e94c6628a5fa0b2df1` |
| CI Verification Run | https://github.com/0thernes/erdos142-erdos160-upper-direct4ap/actions/runs/49718336554 |
| Software Heritage SWHID | `swh:1:snp:654825066f6ce694e6e90bc8c6394021401ea6f4` |
| Wayback Machine Snapshot | Not yet captured |
| External DOI | 10.5281/zenodo.25266997 |

## Core Result

Formalizes the Sharp Quadruple-Sphere Shell {R, R+1, R+2, R+3} in base 2b-1 as a direct 4-AP-free family allowing 3-APs (width-4 sharpness, 3-AP witness (2,8,14), width-5 4-AP (3,9,15,21), exact 4x Behrend density pigeonhole bound, squared-norm ABBA rigidity) together with base-p product lifting, an explicit deterministic sub-3/5 upper bound k^5 <= 59049 * N^3 for all N >= 1 (Z/41Z 9-col, log 9 / log 41 ~ 0.5917), all-prime cubic-norm ABBA obstruction (p >= 5), prefix-2/3 Roth lower reduction, and exact h_160(12) = 3, h_160(13) = 4.

## Lean 4 Formal Verification & Axiom Allowlist

- **Framework:** Pure Lean 4.35.0 zero-Mathlib zero-bv_decide Palomar v0.4 formalization (6 module-clean Lean files, 8 Palomar targets in Solution.lean checked against Challenge.lean placeholders, 0 sorry in proofs, 0 custom axioms, 0 native_decide, strictly within [propext, Classical.choice, Quot.sound]; locally checked with lean, leanchecker, leanchecker-paranoid, con-leche --verified 58,233 decls, con-ron --verified 58,233 decls, nanoda_bin 59,662 decls; 6/6 exact Python oracle; live GREEN Ubuntu CI 49718336554)
- **Library Entry Point:** `Solution.lean`
- **Primary Axiom Audit Script:** `VerifyAxioms.lean`
- **Permitted Axioms:** `propext, Classical.choice, Quot.sound`

## Verification Boundary (Honest Epistemic Scope)

Explicitly distinguishes our deterministic polynomial upper bound N^(0.5917) from stronger external probabilistic subpolynomial upper bounds (Shi-Dong arXiv:2607.20752; 555tery Lean+Mathlib PR #1) and Strijker numerical Python direct 4-AP cone-tower constant (< 2.50725). Live published Zenodo DOI 10.5281/zenodo.25266997 (Concept 10.5281/zenodo.25266996) verified on ORCID 0009-0006-8168-9648 and OpenAIRE (od______2659::e2931da331148459e2d6463a2106b1e9); permanent Software Heritage full snapshot swh:1:snp:654825066f6ce694e6e90bc8c6394021401ea6f4 archived (request #2766144). Companion Zenodo Preprint DOI 10.5281/zenodo.25266238 (Concept 10.5281/zenodo.25266237) published live with ORCID 0009-0006-8168-9648. Erdos Problems #142 and #160 remain strictly OPEN. Preprint not peer reviewed; AI assistance transparently disclosed. Claims 0/2,000 external Mega-Atlas grand problems retired.

## Independent Reproduction & Falsification Protocol

To verify or attempt to falsify this paper from scratch:

```bash
git clone --recursive https://github.com/0thernes/0thernes-research-archive.git
cd 0thernes-research-archive
cd repos/erdos142-erdos160-upper-direct4ap && lake build Erdos160Direct4AP Solution VerifyAxioms && lake env lean VerifyAxioms.lean && python3 scripts/oracle_verify.py
```
