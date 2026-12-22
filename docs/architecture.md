# Archive Architecture (`docs/architecture.md`)

`0thernes-research-archive` is the **single canonical public master hub** organizing all public scientific outputs authored by Alexander Stephen Donahue (`ORCID 0009-0006-8168-9648`) into **three strictly separated epistemic tiers** (**148 entries**: 74 Tier I + 17 Tier II + 57 Tier III), backed by **90 pinned public Git submodules** under `repos/`, a **188-result audited Results Ledger** (`RESULTS.md` generated from `registry/RESULTS_LEDGER.json`), a **42-row Solved Sub-Conjectures & Mega-Atlas V2 Bridge**, an **hourly-refreshed Upstream Ecosystem Mirror** (the current count is generated in `registry/LIVE_ECOSYSTEM_MIRROR.json` and `registry/PUBLIC_REPO_INVENTORY.json`), a unified SHA-256 integrity manifest (`CHECKSUMS.sha256` & `data/MANIFEST.sha256`), and an immutable DigiCert RFC 3161 TSA–sealed frozen release manifest (`data/RELEASE_FREEZE.sha256` + `data/RELEASE_FREEZE.sha256.tsr`).

```mermaid
flowchart LR
    UP["Upstream Public 0thernes/* Repos (66 tracked)"] -->|hourly cron; repository_dispatch optional, not configured| LS["scripts/live_sync.py"]
    R1["registry/PAPERS.json<br/>Tier I: 74 Standalone Preprints"] --> V["scripts/verify_archive.py"]
    R2["registry/BUILD_PAPERS.json<br/>Tier II: 17 Builds · 1,119 Lean Decls at pins"] --> V
    R3["registry/LAWS_AND_DISCOVERIES.json<br/>Tier III: 57 Laws, Claims & Atlases"] --> V
    RL["registry/RESULTS_LEDGER.json<br/>104 Audited Results"] --> BL["scripts/build_ledger.py -> RESULTS.md"]
    BL --> V
    BR["registry/SOLVED_AND_ATLAS_BRIDGE.json<br/>0/1900 Grand · 3 Answered Preprint Questions"] --> V
    LS --> LM["registry/LIVE_ECOSYSTEM_MIRROR.json/.md & PUBLIC_REPO_INVENTORY.json"]
    LM --> V
    PR["scripts/privacy.py<br/>Hashed Privacy Firewall"] --> V
    S["repos/* (90 Pinned Public Submodules)"] --> V
    V --> C["CHECKSUMS.sha256 & data/MANIFEST.sha256"]
    V --> FZ["data/RELEASE_FREEZE.sha256 + DigiCert .tsr"]
    V --> D["Per-Entry METADATA.json + EVIDENCE.md"]
    V --> P["scripts/build_site.py -> WCAG 2.2 AA Pages Portal"]
```

## Verification Invariants

1. **Single-script deterministic derivation (`scripts/verify_archive.py --sync`):** Regenerates all `METADATA.json`, `EVIDENCE.md`, `registry/*.md`, `CHECKSUMS.sha256`, `data/MANIFEST.sha256`, and `data/RELEASE_FREEZE.sha256` directly from the canonical JSON registries (verified idempotent by B14 tests).
2. **Audited Results Ledger (`scripts/build_ledger.py --check`):** Deterministically renders `RESULTS.md` from `registry/RESULTS_LEDGER.json` (104 audited results across Sections A–F), checks schema/prior-work/promotional-language/staleness invariants, and enforces full Tier I + Tier II coverage ([ADR 0003](adr/0003-numbered-results-ledger.md)).
3. **Scheduled upstream mirror (`scripts/live_sync.py` + `.github/workflows/live-sync.yml`, hourly):** Tracks live `main` HEADs, latest releases, and CI status across every tracked public non-fork `0thernes/*` repository (count in `registry/LIVE_ECOSYSTEM_MIRROR.json`) without disturbing immutable release-pinned frozen PDFs or invalidating `data/RELEASE_FREEZE.sha256.tsr`.
4. **Exact submodule commit pinning, table continuity, prose count parity & A24 size caps:** Every `pinned_commit` in `PAPERS.json` and `BUILD_PAPERS.json` matches `git ls-files --stage repos` (`65` submodules), `README.md` registry tables cannot be split by blank lines, prose counts across all `COUNT_GUARDED_FILES` (including `HARDENING_INDEX.md` and `docs/architecture.md`) match exact registry totals, `SOLVED_AND_ATLAS_BRIDGE.json` enforces exact version parity against the registries, and every archived file is strictly `< 5 MB`.
5. **Strict axiom, identity, link, TSA & ORCID enforcement:** Every entry carries ORCID `0009-0006-8168-9648`, zero unformed `"0thernes LLC"` assertions, an explicit `verification_boundary`, Lean axiom allowlists strictly within `[propext, Classical.choice, Quot.sound]`, valid DigiCert RFC 3161 TSA digest binding, and zero broken relative markdown links in hub-authored files.
6. **Public-only privacy firewall (`scripts/privacy.py`):** Zero private repositories or third-party forks may appear anywhere in `registry/`, `repos/`, `llms.txt`, `docs/`, or `.gitmodules`, verified using salted SHA-256 digests so private slugs never appear in plaintext.
