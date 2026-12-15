# Discovery / Law / Pre-Registered Evidence Dossier — `0TH-DISC-045`

**Title:** Erdős Problem #142 Standalone Suite (erdos-142-mb5-minimax-lean4): Complete Pure-Kernel Zero-Mathlib Lean 4.35.0 Proof of M_BF(5) <= 32 (79,394 DAG Nodes, 1,640,486 Breaker Replies, Zero C++ TCB)  
**Author:** Alexander Stephen Donahue (Independent Researcher, Spokane, Washington, USA, ORCID [`0009-0006-8168-9648`](https://orcid.org/0009-0006-8168-9648))  
**Epistemic Tier:** `formal_lean4_and_computational_certificates`  
**Domain:** Combinatorial Game Theory / Ramsey Theory / Formal Verification · **Date:** 2026-12-15

## Source Provenance & Frozen Snapshots

| Field | Value |
|---|---|
| Source Repository | https://github.com/0thernes/erdos-142-mb5-minimax-lean4 |
| Branch / Ref | `main` @ `68f6b8f12f60b61eb32edda578ab5b7743fd6463` |
| Frozen Snapshot | `discoveries/0TH-DISC-045_erdos-142-mb5-minimax-lean4/README.md` (from `https://github.com/0thernes/erdos-142-mb5-minimax-lean4@68f6b8f12f60b61eb32edda578ab5b7743fd6463:README.md`) |
| Snapshot SHA-256 | `2c32b65b17183a855d058504037ac8b3cb643dc556c9146da5cd0306c5c6af9a` |
| Frozen Snapshot | `discoveries/0TH-DISC-045_erdos-142-mb5-minimax-lean4/CHECKSUMS.sha256` (from `https://github.com/0thernes/erdos-142-mb5-minimax-lean4@68f6b8f12f60b61eb32edda578ab5b7743fd6463:CHECKSUMS.sha256`) |
| Snapshot SHA-256 | `21fb27b86e792d4011647e50a205c49cbcbfa80a3c9d314178c3647f102ae3d1` |

## Summary

Complete pure-kernel zero-Mathlib Lean 4.35.0 proof of M_BF(5) <= 32 (MB5MinimaxCert.mb5_32_maker_wins and Palomar-isolated MB5MinimaxCert.Palomar.target_mb5_32_maker_wins), verifying all 16 symmetry-reduced Breaker openings (79,394 DAG nodes, 1,640,486 Breaker replies across 112 5-AP lines on {0,...,31}) plus board-reversal symmetry x -> 31 - x with zero sorry, zero native_decide, strictly [propext, Classical.choice, Quot.sound], and lake env leanchecker --fresh MB5MinimaxCert EXIT 0. Eliminates the C++ minimax solver from the trusted computing base for the N=32 upper bound (paired with erdos-142-atlas/lab/mb5_boundary/ for N=31 lower defense giving M_BF(5) = 32). Erdos Problem #142 remains open.

## Verification Boundary (Honest Epistemic Scope)

The N=32 Maker winning strategy (M_BF(5) <= 32) is 100% Lean 4 kernel verified (leanchecker --fresh EXIT 0, zero native_decide); the matching N=31 Breaker defense lower bound remains verified by independent C++20/Rust checkers in erdos-142-atlas/lab/mb5_boundary/. Not externally peer reviewed, AI assistance disclosed, and Erdos Problem #142 remains open.
