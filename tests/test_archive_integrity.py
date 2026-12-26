"""Automated integrity, property-based, negative, mutation, failure-injection, link, and privacy-firewall tests for 0thernes-research-archive."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import urllib.error
from pathlib import Path
from typing import Any

import jsonschema
import pytest
import yaml
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_site as bs  # noqa: E402
import live_sync as ls  # noqa: E402
import privacy  # noqa: E402
import verify_archive as va  # noqa: E402

# A synthetic name used to exercise the firewall; it is not one of the owner's repositories.
SYNTHETIC_PRIVATE = "example-nonpublic-repo"


def test_repo_yaml_validates_against_schema() -> None:
    schema = json.loads((ROOT / "repo-standard.schema.json").read_text(encoding="utf-8"))
    manifest = yaml.safe_load((ROOT / "repo.yaml").read_text(encoding="utf-8"))
    jsonschema.validate(instance=manifest, schema=schema)
    assert manifest["standard"] == "1.2.0"


def test_single_version_consistency() -> None:
    ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", ver)
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(rf"^## \[?v?{re.escape(ver)}\]?", changelog, re.M)
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert str(cff["version"]) == ver


def test_r4_no_banned_files() -> None:
    for rel in (
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/pull_request_template.md",
        ".github/dependabot.yml",
        "renovate.json",
        ".github/copilot-instructions.md",
        ".github/FUNDING.yml",
    ):
        assert not (ROOT / rel).exists(), f"R4 banned file present: {rel}"


def test_privacy_firewall_no_private_repos() -> None:
    """No non-public repository name appears in the archive's registries, code, tests or docs."""
    assert va.check_privacy_firewall(ROOT) == []
    assert len(privacy.PRIVATE_SHA256) > 0
    assert all(re.fullmatch(r"[0-9a-f]{64}", h) for h in privacy.PRIVATE_SHA256)


def test_privacy_firewall_detects_a_leak_without_naming_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Mutation test: a planted non-public name is caught, and the report does not repeat it."""
    planted = frozenset({privacy.digest(SYNTHETIC_PRIVATE)})
    monkeypatch.setattr(privacy, "PRIVATE_SHA256", planted)
    text = f"see https://github.com/0thernes/{SYNTHETIC_PRIVATE.upper()}/blob/main/x.md and repos/other"
    assert privacy.private_names_in(text) == [SYNTHETIC_PRIVATE.upper()]
    assert privacy.private_names_in("nothing private here") == []
    # Hyphenated neighbours are different names: a prefix or suffix must not match.
    assert privacy.private_names_in(f"{SYNTHETIC_PRIVATE}-fork x{SYNTHETIC_PRIVATE}") == []
    (tmp_path / "registry").mkdir()
    (tmp_path / "README.md").write_text(f"links: {SYNTHETIC_PRIVATE}\n", encoding="utf-8")
    issues = va.check_privacy_firewall(tmp_path)
    assert issues and all(SYNTHETIC_PRIVATE not in i for i in issues), issues
    # Regression guard: Tier I/II/III snapshot trees (papers/, builds/, discoveries/) are also scanned.
    for tree in ("papers", "builds", "discoveries"):
        troot = tmp_path / f"case_{tree}"
        (troot / tree).mkdir(parents=True)
        (troot / tree / "note.md").write_text(f"ref: {SYNTHETIC_PRIVATE}\n", encoding="utf-8")
        t_issues = va.check_privacy_firewall(troot)
        assert t_issues and all(SYNTHETIC_PRIVATE not in i for i in t_issues), (tree, t_issues)


def test_active_archive_headers_and_registries_no_unformed_llc() -> None:
    for rel in va.ACTIVE_IDENTITY_FILES:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        assert "0thernes LLC" not in txt, f"Unformed entity '0thernes LLC' found in {rel}"

    for reg_rel, key in (
        ("registry/PAPERS.json", "papers"),
        ("registry/BUILD_PAPERS.json", "builds"),
        ("registry/LAWS_AND_DISCOVERIES.json", "discoveries"),
    ):
        entries = json.loads((ROOT / reg_rel).read_text(encoding="utf-8"))[key]
        for entry in entries:
            assert "0thernes LLC" not in str(entry.get("affiliation", "")), (
                f"Unformed LLC in {reg_rel} entry {entry['id']}"
            )


def test_zero_broken_relative_markdown_links() -> None:
    broken = va.check_markdown_links(ROOT)
    assert broken == [], "\n".join(broken)


def test_verify_archive_end_to_end_and_data_manifest_parity() -> None:
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify_archive.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "PASS:" in proc.stdout

    c1 = (ROOT / "CHECKSUMS.sha256").read_text(encoding="utf-8").strip()
    c2 = (ROOT / "data" / "MANIFEST.sha256").read_text(encoding="utf-8").strip()
    assert c1 == c2


def test_consolidated_latest_entries_registered() -> None:
    papers = {
        p["id"]: p
        for p in json.loads((ROOT / "registry" / "PAPERS.json").read_text(encoding="utf-8"))["papers"]
    }
    assert len(papers) == 127
    assert papers["0TH-2026-127"]["slug"] == "erdos-142-dflow-c07-bernstein-triple-crown-paley-and-160-inverse"
    assert papers["0TH-2026-127"]["version"] == "v1.0.1"
    assert papers["0TH-2026-127"]["lean_verification"]["audited_theorems"] == 79
    assert papers["0TH-2026-127"]["preservation"]["software_heritage"] == "swh:1:snp:47ed238b501643abeacb467ee147ad700ae85c65"
    assert papers["0TH-2026-126"]["slug"] == "erdos-142-dflow-allk-shannon-allodd-4cbarriers-eg2755-tier11"
    assert papers["0TH-2026-126"]["version"] == "v1.0.0"
    assert papers["0TH-2026-126"]["lean_verification"]["audited_theorems"] == 47
    assert papers["0TH-2026-126"]["preservation"]["software_heritage"] == "swh:1:snp:8f9e84922e15808ff9a5034ed31638c916bc9fdf"
    assert papers["0TH-2026-125"]["slug"] == "erdos-142-all-odd-shannon-sa3-dflow-and-m19-m21-crowns"
    assert papers["0TH-2026-125"]["version"] == "v1.0.0"
    assert papers["0TH-2026-125"]["lean_verification"]["audited_theorems"] == 58
    assert papers["0TH-2026-125"]["preservation"]["software_heritage"] == "swh:1:snp:fc52fb63ed4360677a7f0ed94d499fefb5cd5c9a"
    assert papers["0TH-2026-124"]["slug"] == "erdos-142-e35-universal-bridge-lean4"
    assert papers["0TH-2026-124"]["version"] == "v1.0.0"
    assert papers["0TH-2026-124"]["lean_verification"]["audited_theorems"] == 15
    assert papers["0TH-2026-124"]["preservation"]["software_heritage"] == "swh:1:snp:f0d86f3fd6c4a587940f339da92ec318b51222b4"
    assert papers["0TH-2026-123"]["slug"] == "erdos-142-sa3-952-alln-lean4"
    assert papers["0TH-2026-123"]["version"] == "v1.0.0"
    assert papers["0TH-2026-123"]["lean_verification"]["audited_theorems"] == 12
    assert papers["0TH-2026-123"]["preservation"]["software_heritage"] == "swh:1:snp:998a737f192b636612029b606391dc8d96072791"
    assert papers["0TH-2026-122"]["slug"] == "erdos-142-multiroot-cyclotomic-lifts"
    assert papers["0TH-2026-122"]["version"] == "v1.0.0"
    assert papers["0TH-2026-122"]["lean_verification"]["audited_theorems"] == 23
    assert papers["0TH-2026-122"]["preservation"]["software_heritage"] == "swh:1:rev:08d909d967156d08211d39782c27f2e7af9019aa"
    assert papers["0TH-2026-121"]["slug"] == "erdos-142-allpower-crt-r4-k4d5-c2z7-and-nonabelian-3ap"
    assert papers["0TH-2026-121"]["version"] == "v1.0.0"
    assert papers["0TH-2026-121"]["lean_verification"]["audited_theorems"] == 56
    assert papers["0TH-2026-121"]["preservation"]["software_heritage"] == "swh:1:snp:94c8cabc02543d5b3e88ae818574b2dc650d2d67"
    assert papers["0TH-2026-120"]["slug"] == "erdos-142-triple-crown-dflow-cube-and-obstruction-engine"
    assert papers["0TH-2026-120"]["version"] == "v1.0.0"
    assert papers["0TH-2026-120"]["lean_verification"]["audited_theorems"] == 43
    assert papers["0TH-2026-120"]["preservation"]["software_heritage"] == "swh:1:snp:3340d4220be5bfc9872a4f6afedbbb03b0b8118b"
    assert papers["0TH-2026-119"]["slug"] == "erdos-142-period6-cyclotomic-rankin-and-m01-apex"
    assert papers["0TH-2026-119"]["version"] == "v1.0.0"
    assert papers["0TH-2026-119"]["lean_verification"]["audited_theorems"] == 65
    assert papers["0TH-2026-119"]["preservation"]["software_heritage"] == "swh:1:snp:4ed8412d509aa45d9ee937d3678e122c35a331ac"
    assert papers["0TH-2026-118"]["slug"] == "erdos-142-dflow-chromatic-rainbow-capset-and-sarkozy-crowns"
    assert papers["0TH-2026-118"]["version"] == "v1.0.0"
    assert papers["0TH-2026-118"]["lean_verification"]["audited_theorems"] == 43
    assert papers["0TH-2026-118"]["preservation"]["software_heritage"] == "swh:1:snp:3a14184b00c244f83e6ca6c4eab4d174e169ca06"
    assert papers["0TH-2026-117"]["slug"] == "erdos142-sarkozy-4b-window-automaton"
    assert papers["0TH-2026-117"]["version"] == "v1.0.0"
    assert papers["0TH-2026-117"]["lean_verification"]["audited_theorems"] == 44
    assert papers["0TH-2026-117"]["preservation"]["software_heritage"] == "swh:1:snp:a97c0d6b24aeb51b7a7a6cf965b754e3d94413d6"
    assert papers["0TH-2026-116"]["slug"] == "erdos-142-dflow-c07-m03mix-m04cubic-and-triple-crown-bridges"
    assert papers["0TH-2026-116"]["version"] == "v1.0.0"
    assert papers["0TH-2026-116"]["lean_verification"]["audited_theorems"] == 75
    assert papers["0TH-2026-116"]["preservation"]["software_heritage"] == "swh:1:snp:5ec4a956e6fd3a541d4e90d37e4a10c9aed5386e"
    assert papers["0TH-2026-115"]["slug"] == "erdos-142-shannon-all-odd-cycles-and-shifted-expansion"
    assert papers["0TH-2026-115"]["version"] == "v1.0.2"
    assert papers["0TH-2026-115"]["lean_verification"]["audited_theorems"] == 25
    assert papers["0TH-2026-115"]["preservation"]["software_heritage"] == "swh:1:snp:7e2faae3832218b8510b33411e9778ec2d7ddf15"
    assert papers["0TH-2026-114"]["slug"] == "erdos-142-wave9-dflow-allk-spectral-crowns-and-f7-exact22"
    assert papers["0TH-2026-114"]["version"] == "v1.0.0"
    assert papers["0TH-2026-114"]["lean_verification"]["audited_theorems"] == 25
    assert papers["0TH-2026-114"]["preservation"]["software_heritage"] == "swh:1:snp:27219e43be7f6ea848102917ed4f3223af6d0874"
    assert papers["0TH-2026-113"]["slug"] == "erdos-142-dflow-leng-milicevic-green-peluse-and-4c-scope-gates"
    assert papers["0TH-2026-113"]["version"] == "v1.0.0"
    assert papers["0TH-2026-113"]["lean_verification"]["audited_theorems"] == 64
    assert papers["0TH-2026-113"]["preservation"]["software_heritage"] == "swh:1:snp:51d6180fa63a7e2608b63f8adba7c0922a88da09"
    assert papers["0TH-2026-112"]["slug"] == "erdos-142-base9-cyclotomic-alltier-rankin-crowns"
    assert papers["0TH-2026-112"]["version"] == "v1.0.0"
    assert papers["0TH-2026-112"]["lean_verification"]["audited_theorems"] == 28
    assert papers["0TH-2026-112"]["preservation"]["software_heritage"] == "swh:1:snp:9eed51c62ef5681ed7fa6262a8df1360267b351b"
    assert papers["0TH-2026-111"]["slug"] == "erdos-142-dflow-duals-spectral-escape-zhi-flag-psd-and-rosa-crowns"
    assert papers["0TH-2026-111"]["version"] == "v1.0.0"
    assert papers["0TH-2026-111"]["lean_verification"]["audited_theorems"] == 36
    assert papers["0TH-2026-111"]["preservation"]["software_heritage"] == "swh:1:snp:265aeb903ad3c47d05ccf0dbbbda37e0984a2d71"
    assert papers["0TH-2026-110"]["slug"] == "erdos-142-multicutoff-coupled-skipping-roth"
    assert papers["0TH-2026-110"]["version"] == "v1.0.0"
    assert papers["0TH-2026-110"]["lean_verification"]["audited_theorems"] == 23
    assert papers["0TH-2026-110"]["preservation"]["software_heritage"] == "swh:1:snp:9cf779cf0393ce4cbf6803cc3bc9ed3a5f8ff5bb"
    assert papers["0TH-2026-109"]["slug"] == "erdos-142-tier3-periodic-lifts-lean4"
    assert papers["0TH-2026-109"]["version"] == "v1.1.0"
    assert papers["0TH-2026-109"]["lean_verification"]["audited_theorems"] == 36
    assert papers["0TH-2026-108"]["slug"] == "erdos-142-allpower-sarkozy-allprime-sanders-lasserre-u3-and-3dcorners"
    assert papers["0TH-2026-108"]["version"] == "v1.0.0"
    assert papers["0TH-2026-108"]["lean_verification"]["audited_theorems"] == 62
    assert papers["0TH-2026-108"]["preservation"]["software_heritage"] == "swh:1:rev:eed99874df7bd8b2c32b0cccf64f78bc02622c72"
    assert papers["0TH-2026-107"]["slug"] == "erdos-142-kelleymeka-f5-gt12-nilbohr-allk-sa2-lasserre-and-shannon-1mod4"
    assert papers["0TH-2026-107"]["version"] == "v1.0.0"
    assert papers["0TH-2026-107"]["lean_verification"]["audited_theorems"] == 91
    assert papers["0TH-2026-107"]["preservation"]["software_heritage"] == "swh:1:snp:a3390a8dc4dc1527274d738be7e3e0b8c42accee"
    assert papers["0TH-2026-106"]["slug"] == "erdos-142-dp1-behrend-sarkozy-crt-ag3-and-sa-duals"
    assert papers["0TH-2026-106"]["version"] == "v1.0.0"
    assert papers["0TH-2026-106"]["lean_verification"]["audited_theorems"] == 66
    assert papers["0TH-2026-106"]["preservation"]["software_heritage"] == "swh:1:snp:54ad163debc3a234d1bb21f6c6f49bd1d1988022"
    assert papers["0TH-2026-105"]["slug"] == "erdos-142-bourgain1999-r3-z-containers-beck-sabatini-and-knapp-crowns"
    assert papers["0TH-2026-105"]["version"] == "v1.0.1"
    assert papers["0TH-2026-105"]["lean_verification"]["audited_theorems"] == 77
    assert papers["0TH-2026-105"]["preservation"]["software_heritage"] == "swh:1:snp:94b9f96a8ec44d90f86301d90927c232859d4b96"
    assert papers["0TH-2026-104"]["slug"] == "erdos-142-superkovacs-ag3-pachpalincza-z6-and-krachun-lift"
    assert papers["0TH-2026-104"]["version"] == "v1.0.0"
    assert papers["0TH-2026-104"]["lean_verification"]["audited_theorems"] == 47
    assert papers["0TH-2026-104"]["preservation"]["software_heritage"] == "swh:1:snp:64ffa07d9fe1f11aae6f261a8b1e2dd355cbbabf"
    assert papers["0TH-2026-103"]["slug"] == "erdos-142-hadamard-atg-powers-gauss-z9-and-lovasz-cycles"
    assert papers["0TH-2026-103"]["version"] == "v1.0.0"
    assert papers["0TH-2026-103"]["lean_verification"]["audited_theorems"] == 80
    assert papers["0TH-2026-103"]["preservation"]["software_heritage"] == "swh:1:snp:1cf36732f262992063b633286a57a6e900b043b5"
    assert papers["0TH-2026-102"]["slug"] == "erdos-142-containers-beck-sabatini-supersat-and-entropic-u3"
    assert papers["0TH-2026-102"]["version"] == "v1.0.0"
    assert papers["0TH-2026-102"]["lean_verification"]["audited_theorems"] == 69
    assert papers["0TH-2026-102"]["preservation"]["software_heritage"] == "swh:1:snp:4464d3532a36ccdff2c48e0f06b92b2bf224bc3a"
    assert papers["0TH-2026-101"]["slug"] == "erdos-142-omnidomain-atg-nof-fink-dual-and-nonclassical-crowns"
    assert papers["0TH-2026-101"]["version"] == "v1.0.0"
    assert papers["0TH-2026-101"]["lean_verification"]["audited_theorems"] == 102
    assert papers["0TH-2026-101"]["preservation"]["software_heritage"] == "swh:1:snp:7b2865984e167bf0d63f81314e394628876c6329"
    assert papers["0TH-2026-100"]["slug"] == "erdos-142-pfr-bohr-skew-corners-and-paley-chains"
    assert papers["0TH-2026-100"]["version"] == "v1.0.0"
    assert papers["0TH-2026-100"]["lean_verification"]["audited_theorems"] == 64
    assert papers["0TH-2026-100"]["preservation"]["software_heritage"] == "swh:1:snp:b8a1c5fd20ae4c6134f3d8043252d626e6f37444"
    assert papers["0TH-2026-099"]["slug"] == "erdos-142-metabarriers-u2r-vdw-flags-and-ramsey-multiplicity"
    assert papers["0TH-2026-099"]["version"] == "v1.0.0"
    assert papers["0TH-2026-099"]["lean_verification"]["audited_theorems"] == 85
    assert papers["0TH-2026-099"]["preservation"]["software_heritage"] == "swh:1:snp:42846eda3ef5216e40aeee23d53433af503aeda9"
    assert papers["0TH-2026-098"]["slug"] == "erdos-142-u3-alpha8-flag-psd-barrier-rosa-korsky"
    assert papers["0TH-2026-098"]["version"] == "v1.0.0"
    assert papers["0TH-2026-098"]["lean_verification"]["audited_theorems"] == 94
    assert papers["0TH-2026-098"]["preservation"]["software_heritage"] == "swh:1:snp:dfb3e14346ef29a80fcffc5b01a6e59aab0cc62f"
    assert papers["0TH-2026-097"]["slug"] == "erdos-142-sarkozy-peluse-hardy-rttv-crowns"
    assert papers["0TH-2026-097"]["version"] == "v1.0.0"
    assert papers["0TH-2026-097"]["lean_verification"]["audited_theorems"] == 63
    assert papers["0TH-2026-097"]["preservation"]["software_heritage"] == "swh:1:snp:d791cfb7981f7f8e049077b4249a189ad390dcae"
    assert papers["0TH-2026-096"]["slug"] == "erdos-142-sanders-bogolyubov-bonami-mann-and-sidon-extremals"
    assert papers["0TH-2026-096"]["version"] == "v1.0.0"
    assert papers["0TH-2026-096"]["lean_verification"]["audited_theorems"] == 57
    assert papers["0TH-2026-096"]["preservation"]["software_heritage"] == "swh:1:snp:d33c16c009d65830eaf457755e0fcc4def2e735a"
    assert papers["0TH-2026-095"]["slug"] == "erdos-142-freiman3k4-vosper-nullstellensatz-and-ruzsa-modeling"
    assert papers["0TH-2026-095"]["version"] == "v1.0.0"
    assert papers["0TH-2026-095"]["lean_verification"]["audited_theorems"] == 40
    assert papers["0TH-2026-095"]["preservation"]["software_heritage"] == "swh:1:snp:d7247a5eb9bf84bdb8d5b015ec32411135c2ec3a"
    assert papers["0TH-2026-094"]["slug"] == "erdos-142-linear-reverse-rank-tier8-frontier"
    assert papers["0TH-2026-094"]["version"] == "v1.0.0"
    assert papers["0TH-2026-094"]["lean_verification"]["audited_theorems"] == 76
    assert papers["0TH-2026-094"]["preservation"]["software_heritage"] == "swh:1:snp:55dbeb4be03186166f0cc9444efabee17889225e"
    assert papers["0TH-2026-093"]["slug"] == "erdos-142-roth-shidong-heisenberg-tier8"
    assert papers["0TH-2026-093"]["version"] == "v1.0.0"
    assert papers["0TH-2026-093"]["lean_verification"]["audited_theorems"] == 73
    assert papers["0TH-2026-093"]["preservation"]["software_heritage"] == "swh:1:snp:d7fc5a358751396e41855134633f9c89cf6c0af2"
    assert papers["0TH-2026-092"]["slug"] == "erdos-142-norm-varieties-schoen-bsg-and-qc5-obstructions"
    assert papers["0TH-2026-092"]["version"] == "v1.0.0"
    assert papers["0TH-2026-092"]["lean_verification"]["audited_theorems"] == 67
    assert papers["0TH-2026-092"]["preservation"]["software_heritage"] == "swh:1:snp:8afcf1b9d515c8a778aabe44769ec5b0f1858038"
    assert papers["0TH-2026-091"]["slug"] == "erdos-142-unconditional-analytic-crowns"
    assert papers["0TH-2026-091"]["version"] == "v1.0.0"
    assert papers["0TH-2026-091"]["lean_verification"]["audited_theorems"] == 50
    assert papers["0TH-2026-091"]["preservation"]["software_heritage"] == "swh:1:snp:0c45beb9d709bf8fa6d744e1ada4729feea6f12a"
    assert papers["0TH-2026-090"]["slug"] == "erdos-142-coset-derangement-z6-and-allk-gvn"
    assert papers["0TH-2026-090"]["version"] == "v1.0.0"
    assert papers["0TH-2026-090"]["lean_verification"]["audited_theorems"] == 19
    assert papers["0TH-2026-090"]["preservation"]["software_heritage"] == "swh:1:snp:3234b19ccddf91fa41388ca8c561740305cd75ab"
    assert papers["0TH-2026-089"]["slug"] == "erdos-142-kneser-eg-all-tier-frontier"
    assert papers["0TH-2026-089"]["version"] == "v1.0.0"
    assert papers["0TH-2026-089"]["lean_verification"]["audited_theorems"] == 33
    assert papers["0TH-2026-089"]["preservation"]["software_heritage"] == "swh:1:snp:da7389363094139ec1dab36108f13ea7e08fffa4"
    assert papers["0TH-2026-088"]["slug"] == "erdos-142-unexplored-frontiers"
    assert papers["0TH-2026-088"]["version"] == "v1.0.0"
    assert papers["0TH-2026-088"]["lean_verification"]["audited_theorems"] == 64
    assert papers["0TH-2026-088"]["preservation"]["software_heritage"] == "swh:1:rev:35630914cc4ee41d7a2fd4200d58b18fe34a3d39"
    assert papers["0TH-2026-087"]["slug"] == "erdos-142-singularities-s1-s5-wave4"
    assert papers["0TH-2026-087"]["version"] == "v1.0.0"
    assert papers["0TH-2026-087"]["lean_verification"]["audited_theorems"] == 64
    assert papers["0TH-2026-087"]["preservation"]["software_heritage"] == "swh:1:snp:2f607a309fb66fa4fa4be8235a94863f8fecdc2e"
    assert papers["0TH-2026-086"]["slug"] == "erdos-142-seven-frontier-pillars"
    assert papers["0TH-2026-086"]["version"] == "v1.0.0"
    assert papers["0TH-2026-086"]["lean_verification"]["audited_theorems"] == 42
    assert papers["0TH-2026-086"]["preservation"]["software_heritage"] == "swh:1:rev:81ae74bbece99161bf899949c8552820649d8065"
    assert papers["0TH-2026-085"]["slug"] == "erdos-142-karam-z4-exponential-and-extremals"
    assert papers["0TH-2026-085"]["version"] == "v1.0.0"
    assert papers["0TH-2026-085"]["lean_verification"]["audited_theorems"] == 46
    assert papers["0TH-2026-085"]["preservation"]["software_heritage"] == "swh:1:snp:fc466a735976e33be50e35453710cbaaa6ae57e3"
    assert papers["0TH-2026-084"]["slug"] == "erdos-142-ten-frontiers-sweep"
    assert papers["0TH-2026-084"]["version"] == "v1.0.0"
    assert papers["0TH-2026-084"]["lean_verification"]["audited_theorems"] == 82
    assert papers["0TH-2026-084"]["preservation"]["software_heritage"] == "swh:1:rev:350c62d9e16465c35abe1841941f831632e14630"
    assert papers["0TH-2026-083"]["slug"] == "erdos-142-m03-f5-r4-effective"
    assert papers["0TH-2026-083"]["version"] == "v1.0.0"
    assert papers["0TH-2026-083"]["lean_verification"]["audited_theorems"] == 42
    assert papers["0TH-2026-083"]["preservation"]["software_heritage"] == "swh:1:rev:1a96242e3076355162e8c8a36a5cefbeb871a871"
    assert papers["0TH-2026-082"]["slug"] == "erdos-142-battlespace-campaign-v67"
    assert papers["0TH-2026-082"]["version"] == "v1.0.0"
    assert papers["0TH-2026-082"]["lean_verification"]["audited_theorems"] == 48
    assert papers["0TH-2026-082"]["preservation"]["software_heritage"] == "swh:1:rev:7a72d7859c03cd3903e19af727a130c497574a74"
    assert papers["0TH-2026-081"]["slug"] == "erdos-142-ops10-to-21-campaign-v67"
    assert papers["0TH-2026-081"]["version"] == "v1.0.0"
    assert papers["0TH-2026-081"]["lean_verification"]["audited_theorems"] == 65
    assert papers["0TH-2026-081"]["preservation"]["software_heritage"] == "swh:1:rev:deea5e2ec257bd6e37f303a9e0d27a0f8a2bcf98"
    assert papers["0TH-2026-080"]["slug"] == "erdos-142-all-order-gowers-nilpotent-extremals"
    assert papers["0TH-2026-080"]["version"] == "v1.0.0"
    assert papers["0TH-2026-080"]["lean_verification"]["audited_theorems"] == 68
    assert papers["0TH-2026-080"]["preservation"]["software_heritage"] == "swh:1:rev:992ed610bdc942b7c2e06cc4fb84213482e84d8c"
    assert papers["0TH-2026-079"]["slug"] == "erdos-142-five-singularities-s1-s5"
    assert papers["0TH-2026-079"]["version"] == "v1.0.0"
    assert papers["0TH-2026-079"]["lean_verification"]["audited_theorems"] == 75
    assert papers["0TH-2026-079"]["preservation"]["software_heritage"] == "swh:1:rev:7420b882da97315f8b730f6404bce184768ec93a"
    assert papers["0TH-2026-078"]["slug"] == "erdos-142-m04-higher-order-frontier"
    assert papers["0TH-2026-078"]["version"] == "v1.0.0"
    assert papers["0TH-2026-078"]["lean_verification"]["audited_theorems"] == 38
    assert papers["0TH-2026-078"]["preservation"]["software_heritage"] == "swh:1:rev:37f8afa70ebc0f93fa1d171680aac8aa4e2433ce"
    assert papers["0TH-2026-077"]["slug"] == "erdos-142-battlespace-campaign-v65"
    assert papers["0TH-2026-077"]["version"] == "v1.0.0"
    assert papers["0TH-2026-077"]["lean_verification"]["audited_theorems"] == 101
    assert papers["0TH-2026-077"]["preservation"]["software_heritage"] == "swh:1:rev:67b940d126e6a5996c187634c2cc902e290dd00e"
    assert papers["0TH-2026-076"]["slug"] == "erdos-142-eleven-blindspots"
    assert papers["0TH-2026-076"]["version"] == "v1.0.0"
    assert papers["0TH-2026-076"]["lean_verification"]["audited_theorems"] == 64
    assert papers["0TH-2026-076"]["preservation"]["software_heritage"] == "swh:1:rev:eeb17d779e75be9c4c3d4d7823feea70e9c52983"
    assert papers["0TH-2026-075"]["slug"] == "pauli-contextuality-atlas"
    assert papers["0TH-2026-075"]["version"] == "v6.0.0"
    assert papers["0TH-2026-075"]["lean_verification"]["audited_theorems"] == 38
    assert papers["0TH-2026-075"]["preservation"]["software_heritage"] == "swh:1:snp:4c96d3e3d9a3621d419725a042d102cdf23e4d61"
    assert papers["0TH-2026-074"]["slug"] == "erdos-142-battlespace-campaign-v64"
    assert papers["0TH-2026-074"]["version"] == "v1.0.0"
    assert papers["0TH-2026-074"]["lean_verification"]["audited_theorems"] == 34
    assert papers["0TH-2026-074"]["preservation"]["software_heritage"] == "swh:1:rev:35bf7c3d007bbf69aa6ac61af8e26297135f3033"
    assert papers["0TH-2026-047"]["version"] == "v2.0.0"
    assert papers["0TH-2026-047"]["lean_verification"]["audited_theorems"] == 11
    assert papers["0TH-2026-047"]["preservation"]["software_heritage"] == "swh:1:rev:d9b41003fc16f4e9c4a3ea6d2b0edaec1c5e8c83"
    assert papers["0TH-2026-073"]["slug"] == "erdos-142-battlespace-campaign-v63"
    assert papers["0TH-2026-073"]["version"] == "v1.0.0"
    assert papers["0TH-2026-073"]["lean_verification"]["audited_theorems"] == 44
    assert papers["0TH-2026-073"]["preservation"]["software_heritage"] == "swh:1:rev:e717b0c9ce7f1e0270dfe059aad96e52bedf9343"
    assert papers["0TH-2026-072"]["slug"] == "erdos-142-battlespace-campaign-v62"
    assert papers["0TH-2026-072"]["version"] == "v1.0.0"
    assert papers["0TH-2026-072"]["lean_verification"]["audited_theorems"] == 54
    assert papers["0TH-2026-072"]["preservation"]["software_heritage"] == "swh:1:rev:fb7fc12e58a89fba58bbd555427f44552eb534ba"
    assert papers["0TH-2026-071"]["slug"] == "erdos-142-battlespace-campaign-v60"
    assert papers["0TH-2026-071"]["version"] == "v1.0.0"
    assert papers["0TH-2026-071"]["lean_verification"]["audited_theorems"] == 57
    assert papers["0TH-2026-071"]["preservation"]["software_heritage"] == "swh:1:rev:b53271063634ad2e8f72dc31a79bada11b360acc"
    assert papers["0TH-2026-070"]["slug"] == "erdos-142-battlespace-campaign-v61"
    assert papers["0TH-2026-070"]["version"] == "v1.0.0"
    assert papers["0TH-2026-070"]["lean_verification"]["audited_theorems"] == 49
    assert papers["0TH-2026-070"]["preservation"]["software_heritage"] == "swh:1:rev:8de3ba5f9e200a4d14cecd888e2f7d0af29c6542"
    assert papers["0TH-2026-069"]["slug"] == "erdos-142-battlespace-campaign-v59"
    assert papers["0TH-2026-069"]["version"] == "v1.0.0"
    assert papers["0TH-2026-069"]["lean_verification"]["audited_theorems"] == 42
    assert papers["0TH-2026-069"]["preservation"]["software_heritage"] == "swh:1:rev:4b1d8867e3f98a4d8d13cd79548016b7eab0477e"
    assert papers["0TH-2026-068"]["slug"] == "erdos-142-battlespace-campaign-v58"
    assert papers["0TH-2026-068"]["version"] == "v1.0.0"
    assert papers["0TH-2026-068"]["lean_verification"]["audited_theorems"] == 68
    assert papers["0TH-2026-068"]["preservation"]["software_heritage"] == "swh:1:rev:0f76ebce623d68af118dd46e81b27072674807cb"
    assert papers["0TH-2026-067"]["slug"] == "erdos-142-battlespace-campaign-v57"
    assert papers["0TH-2026-067"]["version"] == "v1.0.0"
    assert papers["0TH-2026-067"]["lean_verification"]["audited_theorems"] == 88
    assert papers["0TH-2026-067"]["preservation"]["software_heritage"] == "swh:1:rev:553551f1ac98ee1f777f0345c4d4c60b858f4491"
    assert papers["0TH-2026-066"]["slug"] == "erdos-142-iter136-audited-lean4"
    assert papers["0TH-2026-066"]["version"] == "v1.0.0"
    assert papers["0TH-2026-066"]["lean_verification"]["audited_theorems"] == 4885
    assert papers["0TH-2026-066"]["preservation"]["software_heritage"] == "swh:1:rev:6f477499f08b581472e05918f49a92d528017006"
    assert papers["0TH-2026-065"]["slug"] == "erdos-142-direct-k4-signed-asymmetric-tower"
    assert papers["0TH-2026-065"]["version"] == "v1.0.0"
    assert papers["0TH-2026-065"]["lean_verification"]["audited_theorems"] == 25
    assert papers["0TH-2026-065"]["preservation"]["software_heritage"] == "swh:1:snp:8f7d2b0d8da68855c82192cbcc6047ee9672dcb7"
    assert papers["0TH-2026-064"]["slug"] == "erdos-142-beal-order3-jet-windows"
    assert papers["0TH-2026-064"]["version"] == "v1.0.2"
    assert papers["0TH-2026-064"]["lean_verification"]["audited_theorems"] == 33
    assert papers["0TH-2026-064"]["preservation"]["software_heritage"] == "swh:1:snp:6046f0a7b451135f49418dbf4a1c800ccd400bb8"
    assert papers["0TH-2026-063"]["slug"] == "erdos-142-wave4-spectral-unequal-cascade"
    assert papers["0TH-2026-063"]["version"] == "v1.0.0"
    assert papers["0TH-2026-063"]["lean_verification"]["audited_theorems"] == 35
    assert papers["0TH-2026-063"]["preservation"]["software_heritage"] == "swh:1:snp:b77c7d5ddc391c03f7ce6fc47aeac4da2f8cd3a4"
    assert papers["0TH-2026-062"]["slug"] == "erdos-142-vandermonde-cyclotomic-and-atg-barriers"
    assert papers["0TH-2026-062"]["version"] == "v1.0.4"
    assert papers["0TH-2026-062"]["lean_verification"]["audited_theorems"] == 42
    assert papers["0TH-2026-062"]["preservation"]["software_heritage"] == "swh:1:snp:a2fad3faa771c8b1b54ba1fd6003a9c9d996d416"
    assert papers["0TH-2026-061"]["slug"] == "erdos-142-arithmetic-tensor-geometry"
    assert papers["0TH-2026-061"]["version"] == "v1.0.1"
    assert papers["0TH-2026-061"]["lean_verification"]["audited_theorems"] == 54
    assert papers["0TH-2026-061"]["preservation"]["software_heritage"] == "swh:1:snp:c2adfe7bab24c4bcf82fe4e419f047e94f34a0b2"
    assert papers["0TH-2026-060"]["slug"] == "erdos-142-capset-deg6-unconditional-closure"
    assert papers["0TH-2026-060"]["version"] == "v1.0.0"
    assert papers["0TH-2026-060"]["lean_verification"]["audited_theorems"] == 23
    assert papers["0TH-2026-060"]["preservation"]["software_heritage"] == "swh:1:snp:07db9200306061e214238767ea6f5b2f0002cfd0"
    assert papers["0TH-2026-059"]["slug"] == "erdos-142-behrend-4c-record-v3"
    assert papers["0TH-2026-059"]["version"] == "v1.0.1"
    assert papers["0TH-2026-059"]["lean_verification"]["audited_theorems"] == 26
    assert papers["0TH-2026-059"]["preservation"]["software_heritage"] == "swh:1:snp:5adda103c2e5325b9fd590cc111a0678486edd16"
    assert papers["0TH-2026-058"]["slug"] == "erdos-142-bose-fermi-tensor-frontiers"
    assert papers["0TH-2026-058"]["version"] == "v1.0.0"
    assert papers["0TH-2026-058"]["lean_verification"]["audited_theorems"] == 38
    assert papers["0TH-2026-058"]["preservation"]["software_heritage"] == "swh:1:snp:f37446d449eebc7e7e230db39c0647317db27f62"
    assert papers["0TH-2026-057"]["slug"] == "erdos-142-cyclotomic-spectral-cascade"
    assert papers["0TH-2026-057"]["version"] == "v1.0.0"
    assert papers["0TH-2026-057"]["lean_verification"]["audited_theorems"] == 12
    assert papers["0TH-2026-057"]["preservation"]["doi"] == "10.5281/zenodo.25276688"
    assert papers["0TH-2026-057"]["preservation"]["software_heritage"] == "swh:1:snp:42f0ff876c6645c061a14cb857a3bedb36a12d73"
    assert papers["0TH-2026-056"]["slug"] == "erdos-142-next-100-frontiers-and-sharper-bounds"
    assert papers["0TH-2026-056"]["version"] == "v1.1.0"
    assert papers["0TH-2026-056"]["lean_verification"]["audited_theorems"] == 135
    assert papers["0TH-2026-056"]["preservation"]["doi"] == "10.5281/zenodo.25266886"
    assert papers["0TH-2026-055"]["slug"] == "erdos-142-100-new-frontier-discoveries"
    assert papers["0TH-2026-055"]["version"] == "v1.1.0"
    assert papers["0TH-2026-055"]["lean_verification"]["audited_theorems"] == 135
    assert papers["0TH-2026-055"]["preservation"]["doi"] == "10.5281/zenodo.25266879"
    assert papers["0TH-2026-054"]["slug"] == "erdos-142-grand-attack-reductions-barriers"
    assert papers["0TH-2026-054"]["version"] == "v1.1.0"
    assert papers["0TH-2026-054"]["lean_verification"]["audited_theorems"] == 34
    assert papers["0TH-2026-054"]["preservation"]["doi"] == "10.5281/zenodo.25266875"
    assert papers["0TH-2026-053"]["slug"] == "erdos-142-planar-notch-obstruction"
    assert papers["0TH-2026-053"]["version"] == "v1.0.0"
    assert papers["0TH-2026-053"]["lean_verification"]["audited_theorems"] == 9
    assert papers["0TH-2026-052"]["slug"] == "erdos-142-uniform-doubling-k"
    assert papers["0TH-2026-052"]["version"] == "v1.0.0"
    assert papers["0TH-2026-052"]["lean_verification"]["audited_theorems"] == 15
    assert papers["0TH-2026-051"]["slug"] == "erdos-142-state-of-the-frontier"
    assert papers["0TH-2026-051"]["version"] == "v1.4.0"
    assert papers["0TH-2026-051"]["lean_verification"]["audited_theorems"] == 6
    assert papers["0TH-2026-050"]["slug"] == "erdos-142-ten-frontiers"
    assert papers["0TH-2026-050"]["version"] == "v1.2.0"
    assert papers["0TH-2026-050"]["lean_verification"]["audited_theorems"] == 6
    assert papers["0TH-2026-049"]["slug"] == "erdos142-erdos160-upper-direct4ap"
    assert papers["0TH-2026-049"]["version"] == "v1.0.0"
    assert papers["0TH-2026-049"]["lean_verification"]["audited_theorems"] == 8
    assert papers["0TH-2026-049"]["preservation"]["doi"] == "10.5281/zenodo.25266997"
    assert papers["0TH-2026-048"]["slug"] == "erdos142-mrst-all-prime"
    assert papers["0TH-2026-048"]["version"] == "v2.0.0"
    assert papers["0TH-2026-048"]["lean_verification"]["audited_theorems"] == 9
    assert papers["0TH-2026-048"]["preservation"]["doi"] == "10.5281/zenodo.25266974"
    assert papers["0TH-2026-047"]["slug"] == "erdos142-torus-reducibility-v3"
    assert papers["0TH-2026-047"]["version"] == "v2.0.0"
    assert papers["0TH-2026-047"]["lean_verification"]["audited_theorems"] == 11
    assert papers["0TH-2026-047"]["preservation"]["doi"] == "10.5281/zenodo.25242519"
    assert papers["0TH-2026-046"]["slug"] == "erdos-142-gameproof-oscillation"
    assert papers["0TH-2026-046"]["version"] == "v1.0.0"
    assert papers["0TH-2026-046"]["lean_verification"]["audited_theorems"] == 18
    assert papers["0TH-2026-046"]["preservation"]["doi"] == "10.5281/zenodo.25240338"
    assert papers["0TH-2026-045"]["slug"] == "erdos-142-behrend-4c-multitier"
    assert papers["0TH-2026-045"]["version"] == "v1.0.0"
    assert papers["0TH-2026-045"]["lean_verification"]["audited_theorems"] == 22
    assert papers["0TH-2026-045"]["preservation"]["doi"] == "10.5281/zenodo.25226958"
    assert papers["0TH-2026-044"]["slug"] == "erdos-142-all-order-lasserre"
    assert papers["0TH-2026-044"]["version"] == "v1.0.0"
    assert papers["0TH-2026-044"]["lean_verification"]["audited_theorems"] == 16
    assert papers["0TH-2026-044"]["preservation"]["doi"] == "10.5281/zenodo.25226665"
    assert papers["0TH-2026-043"]["slug"] == "erdos-142-fifty-omni-frontier-discoveries"
    assert papers["0TH-2026-043"]["version"] == "v1.0.0"
    assert papers["0TH-2026-043"]["lean_verification"]["audited_theorems"] == 50
    assert papers["0TH-2026-043"]["preservation"]["doi"] == "10.5281/zenodo.25224624"
    assert papers["0TH-2026-042"]["slug"] == "erdos-142-atlas"
    assert papers["0TH-2026-042"]["version"] == "v0.24.0"
    assert papers["0TH-2026-042"]["lean_verification"]["audited_theorems"] == 13371
    assert papers["0TH-2026-041"]["slug"] == "right2solve"
    assert papers["0TH-2026-041"]["version"] == "v1.3.0"
    assert papers["0TH-2026-041"]["lean_verification"]["audited_theorems"] == 48
    assert papers["0TH-2026-034"]["slug"] == "ybe-perfect-tensor-atlas"
    assert papers["0TH-2026-035"]["slug"] == "ybe-shelf-cycloid-atlas"
    assert papers["0TH-2026-036"]["slug"] == "simplex-laver-frontier"
    assert papers["0TH-2026-037"]["slug"] == "yang-baxter-equational-frontier"
    assert papers["0TH-2026-038"]["slug"] == "fuglede-spectral-tiling-frontier"
    assert papers["0TH-2026-039"]["slug"] == "self-distributive-equational-frontier"
    assert papers["0TH-2026-040"]["slug"] == "chiral-group-tiling-frontier"
    assert papers["0TH-2026-033"]["slug"] == "quadirectional-topological-conduit"
    assert papers["0TH-2026-033"]["version"] == "v1.0.0"
    assert papers["0TH-2026-033"]["lean_verification"]["audited_theorems"] == 54
    assert papers["0TH-2026-032"]["slug"] == "quandle-orbit-conduit-frontier"
    assert papers["0TH-2026-032"]["version"] == "v1.0.0"
    assert papers["0TH-2026-032"]["lean_verification"]["audited_theorems"] == 139
    assert papers["0TH-2026-031"]["slug"] == "pauli-doily-bridge"
    assert papers["0TH-2026-031"]["version"] == "v2.3.0"
    assert papers["0TH-2026-031"]["lean_verification"]["audited_theorems"] == 68
    assert papers["0TH-2026-030"]["slug"] == "erdos-142-frontier-dossier"
    assert papers["0TH-2026-030"]["version"] == "v2.1.0"
    assert papers["0TH-2026-030"]["lean_verification"]["audited_theorems"] == 132
    assert papers["0TH-2026-029"]["slug"] == "barker-hadamard-frontier"
    assert papers["0TH-2026-006"]["version"] == "v2.7.1"
    assert papers["0TH-2026-006"]["lean_verification"]["audited_theorems"] == 903
    assert papers["0TH-2026-009"]["version"] == "v3.9.0"
    assert papers["0TH-2026-009"]["lean_verification"]["audited_theorems"] == 3361
    assert papers["0TH-2026-009"]["lean_verification"]["comparator_targets"] == 37
    assert papers["0TH-2026-009"]["lean_verification"]["explicit_print_axioms"] == 319
    assert papers["0TH-2026-004"]["version"] == "v2.3.0"
    assert papers["0TH-2026-011"]["version"] == "v2.5.0"
    assert papers["0TH-2026-012"]["version"] == "v5.4.0"
    assert papers["0TH-2026-012"]["lean_verification"]["audited_theorems"] == 37
    assert papers["0TH-2026-013"]["slug"] == "p-vs-np-frontier-lab"
    assert papers["0TH-2026-013"]["version"] == "v1.2.0"
    assert papers["0TH-2026-013"]["lean_verification"]["audited_theorems"] == 25
    assert papers["0TH-2026-014"]["slug"] == "monodromia"
    assert papers["0TH-2026-015"]["slug"] == "promislow-fracton-amoeba"
    assert papers["0TH-2026-016"]["slug"] == "zero-error-torus-frontier"
    assert papers["0TH-2026-017"]["slug"] == "octonionica"
    assert papers["0TH-2026-017"]["version"] == "v1.3.0"
    assert papers["0TH-2026-017"]["lean_verification"]["audited_theorems"] == 147
    assert papers["0TH-2026-018"]["slug"] == "apollonian-sandpile-markov"
    assert papers["0TH-2026-018"]["version"] == "v3.0.0"
    assert papers["0TH-2026-018"]["lean_verification"]["audited_theorems"] == 19
    assert papers["0TH-2026-019"]["slug"] == "cayley-dickson-terrace-frontier"
    assert papers["0TH-2026-019"]["version"] == "v2.1.0"
    assert papers["0TH-2026-019"]["lean_verification"]["audited_theorems"] == 35
    assert papers["0TH-2026-020"]["slug"] == "quantum-phasespace-rigidity"
    assert papers["0TH-2026-020"]["version"] == "v2.0.0"
    assert papers["0TH-2026-020"]["lean_verification"]["audited_theorems"] == 23
    assert papers["0TH-2026-021"]["slug"] == "weyl-magic-stabilizer-frontier"
    assert papers["0TH-2026-021"]["version"] == "v2.0.0"
    assert papers["0TH-2026-021"]["lean_verification"]["audited_theorems"] == 31
    assert papers["0TH-2026-022"]["slug"] == "weyl-magic-obstruction-frontier"
    assert papers["0TH-2026-022"]["version"] == "v1.1.1"
    assert papers["0TH-2026-022"]["lean_verification"]["audited_theorems"] == 38
    assert papers["0TH-2026-023"]["slug"] == "quantum-latin-spectrum-frontier"
    assert papers["0TH-2026-023"]["version"] == "v2.1.0"
    assert papers["0TH-2026-023"]["lean_verification"]["audited_theorems"] == 48
    assert papers["0TH-2026-024"]["slug"] == "spectral-eclipse-frontier"
    assert papers["0TH-2026-024"]["version"] == "v1.1.0"
    assert papers["0TH-2026-024"]["lean_verification"]["audited_theorems"] == 572
    assert papers["0TH-2026-025"]["slug"] == "clifford-radon-stabilizers"
    assert papers["0TH-2026-025"]["version"] == "v1.1.0"
    assert papers["0TH-2026-025"]["lean_verification"]["audited_theorems"] == 37
    assert papers["0TH-2026-026"]["slug"] == "schur-clifford-frontier"
    assert papers["0TH-2026-026"]["version"] == "v1.1.0"
    assert papers["0TH-2026-026"]["lean_verification"]["audited_theorems"] == 33
    assert papers["0TH-2026-027"]["slug"] == "nonlocal-magic-spectral-frontier"
    assert papers["0TH-2026-027"]["version"] == "v1.1.0"
    assert papers["0TH-2026-027"]["lean_verification"]["audited_theorems"] == 39
    assert papers["0TH-2026-028"]["slug"] == "quantum-latin-design-frontier"
    assert papers["0TH-2026-028"]["version"] == "v1.0.0"
    assert papers["0TH-2026-028"]["lean_verification"]["audited_theorems"] == 25

    builds = {
        b["id"]: b
        for b in json.loads((ROOT / "registry" / "BUILD_PAPERS.json").read_text(encoding="utf-8"))["builds"]
    }
    assert len(builds) == 17
    assert builds["0TH-BUILD-004"]["version"] == "v0.5.0"
    assert builds["0TH-BUILD-004"]["lean_verification"]["audited_theorems"] == 69
    assert builds["0TH-BUILD-007"]["version"] == "v2.11.0"
    assert builds["0TH-BUILD-007"]["lean_verification"]["audited_theorems"] == 103
    assert builds["0TH-BUILD-010"]["slug"] == "noetic-organism-omega"
    assert builds["0TH-BUILD-011"]["slug"] == "asmodensius-native"
    assert builds["0TH-BUILD-012"]["slug"] == "xiaomi-17t-pro-lab"
    assert builds["0TH-BUILD-015"]["slug"] == "glitchling-jam"
    assert builds["0TH-BUILD-016"]["slug"] == "ALife-Framework"
    assert builds["0TH-BUILD-017"]["slug"] == "beast-civilization"
    assert builds["0TH-BUILD-017"]["version"] == "v1.0.0"
    assert builds["0TH-BUILD-017"]["lean_verification"]["audited_theorems"] == 81

    discs = {
        d["id"]: d
        for d in json.loads((ROOT / "registry" / "LAWS_AND_DISCOVERIES.json").read_text(encoding="utf-8"))["discoveries"]
    }
    assert len(discs) == 57
    assert "0TH-DISC-011" in discs and discs["0TH-DISC-011"]["slug"] == "alife-singularity-omega-package"
    assert "0TH-DISC-012" in discs and discs["0TH-DISC-012"]["slug"] == "omega-triscale-observatory"
    assert "0TH-DISC-014" in discs and discs["0TH-DISC-014"]["slug"] == "erdos-142-dec14-15-lean4-breakthroughs"
    assert "0TH-DISC-015" in discs and discs["0TH-DISC-015"]["slug"] == "erdos-142-dec15-omni-breakthroughs"
    assert "0TH-DISC-016" in discs and discs["0TH-DISC-016"]["slug"] == "erdos-142-dec15-four-pillar-zenodo-palomar"
    assert "0TH-DISC-017" in discs and discs["0TH-DISC-017"]["slug"] == "erdos-142-dec15-five-kernel-suites"
    assert "0TH-DISC-018" in discs and discs["0TH-DISC-018"]["slug"] == "erdos-142-dec15-behrend4c-and-odd-cycle-records"
    assert "0TH-DISC-019" in discs and discs["0TH-DISC-019"]["slug"] == "erdos-142-end-to-end-lean4-behrend-25053376"
    assert "0TH-DISC-044" in discs and discs["0TH-DISC-044"]["slug"] == "erdos-142-uniform-prefix-k3-wall"
    assert "0TH-DISC-045" in discs and discs["0TH-DISC-045"]["slug"] == "erdos-142-mb5-minimax-lean4"
    assert "0TH-DISC-046" in discs and discs["0TH-DISC-046"]["slug"] == "erdos-142-dec15-lrat-dflow-q9-deepmind-closures"
    assert "0TH-DISC-047" in discs and discs["0TH-DISC-047"]["slug"] == "erdos142-nonlinear-split-sa3"
    assert "0TH-DISC-048" in discs and discs["0TH-DISC-048"]["slug"] == "erdos142-logconcavity-leeyang-sector"
    assert "0TH-DISC-049" in discs and discs["0TH-DISC-049"]["slug"] == "erdos142-bounded-step-periodicity"
    assert "0TH-DISC-050" in discs and discs["0TH-DISC-050"]["slug"] == "erdos142-slicerank-behrend-keleti"
    assert "0TH-DISC-051" in discs and discs["0TH-DISC-051"]["slug"] == "erdos142-behrend4c-record-torus"
    assert "0TH-DISC-052" in discs and discs["0TH-DISC-052"]["slug"] == "erdos142-superconst-sos-ag-blockers"
    assert "0TH-DISC-053" in discs and discs["0TH-DISC-053"]["slug"] == "erdos-142-behrend-4c-signed-asymmetric"
    assert "0TH-DISC-054" in discs and discs["0TH-DISC-054"]["slug"] == "erdos142-multistate-k4-k5-towers"
    assert "0TH-DISC-055" in discs and discs["0TH-DISC-055"]["slug"] == "erdos142-universal-cut-split-sa3"
    assert "0TH-DISC-056" in discs and discs["0TH-DISC-056"]["slug"] == "erdos142-torus-3fibre-m73-4d"
    assert "0TH-DISC-057" in discs and discs["0TH-DISC-057"]["slug"] == "erdos142-ut4f3-renyi64-frontier"
    assert "0TH-DISC-058" in discs and discs["0TH-DISC-058"]["slug"] == "erdos-142-end-to-end-6kernel-row-memory-behrend-2505332611"


def test_solved_and_atlas_bridge_epistemic_honesty() -> None:
    """The bridge's solved count is derived from its own classes and agrees with the Results Ledger.

    (Until 2026-11-26 this test pinned the literal 5; the statement audit of that day found that
    three of the five did not answer a question posed in their cited source.)
    """
    bridge = json.loads((ROOT / "registry" / "SOLVED_AND_ATLAS_BRIDGE.json").read_text(encoding="utf-8"))
    assert bridge["mega_atlas_total_problems"] == 2000
    assert bridge["grand_problems_retired"] == 0
    assert bridge["author"]["orcid"] == va.EXPECTED_ORCID
    solved = {e["archive_id"] for e in bridge["entries"] if e["resolution_class"] == "SOLVED_SUB_CONJECTURE"}
    assert bridge["epistemic_summary"]["published_open_subconjectures_proved_in_lean"] == len(solved)
    for entry in bridge["entries"]:
        assert entry["grand_atlas_problem_retired"] is False
        assert entry["honesty_boundary"]
    assert (ROOT / "registry" / "SOLVED_AND_ATLAS_BRIDGE.md").exists()

    ledger = json.loads((ROOT / "registry" / "RESULTS_LEDGER.json").read_text(encoding="utf-8"))
    in_ledger = {r["archive_id"] for r in ledger["results"]}
    answers = {r["archive_id"] for r in ledger["results"]
               if r["kind"] == "ANSWERS_PUBLISHED_QUESTION" and r["status"] == "ACTIVE"}
    # an entry in section A of the ledger must be a solved entry in the bridge ...
    assert answers <= solved, f"ledger answers a question the bridge does not class as solved: {answers - solved}"
    # ... and a solved bridge entry that the ledger has audited must have a section-A result
    assert (solved & in_ledger) <= answers, f"bridge says solved but the audited ledger does not: {(solved & in_ledger) - answers}"


def test_readme_table_continuity_and_split_table_mutant_killed() -> None:
    """Regression & negative mutant test (H-19): README tables stay contiguous; blank-line split is rejected."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert va.check_readme_table_integrity(readme) == []

    mutated = readme.replace("\n| `0TH-BUILD-015` |", "\n\n| `0TH-BUILD-015` |", 1)
    issues = va.check_readme_table_integrity(mutated)
    assert len(issues) == 1
    assert "splits consecutive registry table rows" in issues[0]


def test_rfc3161_release_freeze_tsa_and_tamper_rejection(tmp_path: Path) -> None:
    """Verify DigiCert RFC 3161 TSA token binds data/RELEASE_FREEZE.sha256 and rejects tampered freeze manifests."""
    freeze = ROOT / "data" / "RELEASE_FREEZE.sha256"
    tsr = ROOT / "data" / "RELEASE_FREEZE.sha256.tsr"
    assert freeze.is_file()
    assert tsr.is_file()
    assert va.check_rfc3161_tsa(freeze, tsr) == []

    tampered = tmp_path / "RELEASE_FREEZE.sha256"
    tampered.write_bytes(freeze.read_bytes() + b"\n# tampered\n")
    issues = va.check_rfc3161_tsa(tampered, tsr)
    assert len(issues) == 1
    assert "does not match" in issues[0]


def test_live_sync_privacy_firewall_and_failure_injection() -> None:
    """Negative & failure-injection tests (B06, B21) for live_sync.py."""
    planted = frozenset({privacy.digest(SYNTHETIC_PRIVATE)})
    original = privacy.PRIVATE_SHA256
    privacy.PRIVATE_SHA256 = planted
    try:
        with pytest.raises(ValueError, match="Privacy firewall") as excinfo:
            ls.parse_repo_slug(f"https://github.com/0thernes/{SYNTHETIC_PRIVATE}")
        assert SYNTHETIC_PRIVATE not in str(excinfo.value)
    finally:
        privacy.PRIVATE_SHA256 = original
    assert ls.parse_repo_slug("https://github.com/0thernes/p-vs-np-frontier-lab") == "p-vs-np-frontier-lab"

    with pytest.raises(ValueError, match="Non-0thernes"):
        ls.parse_repo_slug("https://github.com/someone-else/some-repo")

    with pytest.raises(ValueError, match="is private"):
        ls.assert_public_repo_metadata({"private": True, "fork": False, "owner": {"login": "0thernes"}}, "secret")

    with pytest.raises(ValueError, match="third-party fork"):
        ls.assert_public_repo_metadata({"private": False, "fork": True, "owner": {"login": "0thernes"}}, "forked")

    rec = {
        "slug": "p-vs-np-frontier-lab",
        "repository": "https://github.com/0thernes/p-vs-np-frontier-lab",
        "archive_ids": ["0TH-2026-013"],
        "tiers": ["Tier I"],
        "pinned_commit": "01e56da105db4ec7cabb8aa19b8c7f6dfd48ac67",
        "archived_version": "v1.1.0",
        "submodule_path": "repos/p-vs-np-frontier-lab",
        "registered_pages_url": "https://0thernes.github.io/p-vs-np-frontier-lab/",
    }

    def fail_http_500(endpoint: str, token: str | None = None) -> Any:
        raise urllib.error.HTTPError(endpoint, 500, "Internal Server Error", hdrs=None, fp=None)  # type: ignore[arg-type]

    err_state = ls.fetch_repo_live_state(rec, offline=False, token=None, fetcher=fail_http_500)
    assert err_state["sync_status"] == "API_ERROR"
    assert "500" in str(err_state["error"])

    offline_state = ls.fetch_repo_live_state(rec, offline=True, token=None)
    assert offline_state["sync_status"] == "OFFLINE_PIN_ONLY"


def test_offline_sync_keeps_last_known_live_state(tmp_path: Path) -> None:
    """Regression (2026-11-26): an offline run must not replace committed live records with placeholders."""
    reg = tmp_path / "registry"
    reg.mkdir()
    live = {
        "slug": "demo-repo", "archive_ids": ["0TH-2026-999"], "pinned_commit": "a" * 40,
        "sync_status": "EXACT_PIN_MATCH", "live_head_commit": "a" * 40, "ci_conclusion": "success",
    }
    stale = dict(live, slug="moved-repo", pinned_commit="b" * 40)
    (reg / "LIVE_ECOSYSTEM_MIRROR.json").write_text(
        json.dumps({"sync_mode": "live-github-api", "repositories": [live, stale]}), encoding="utf-8"
    )
    offline = [
        {"slug": "demo-repo", "archive_ids": ["0TH-2026-999"], "pinned_commit": "a" * 40, "sync_status": "OFFLINE_PIN_ONLY"},
        {"slug": "moved-repo", "archive_ids": ["0TH-2026-999"], "pinned_commit": "c" * 40, "sync_status": "OFFLINE_PIN_ONLY"},
        {"slug": "new-repo", "archive_ids": ["0TH-2026-998"], "pinned_commit": "d" * 40, "sync_status": "OFFLINE_PIN_ONLY"},
    ]
    kept = ls.preserve_last_known_live_state(tmp_path, offline)
    assert kept[0]["sync_status"] == "EXACT_PIN_MATCH" and kept[0]["ci_conclusion"] == "success"
    assert kept[1]["sync_status"] == "OFFLINE_PIN_ONLY", "a moved pin must not inherit stale live data"
    assert kept[2]["sync_status"] == "OFFLINE_PIN_ONLY"


def test_live_sync_api_errors_preserve_last_known_good_mirror(monkeypatch: pytest.MonkeyPatch) -> None:
    """A failed live refresh must not overwrite the canonical mirror with null metadata."""
    mirror_paths = (
        ROOT / "registry" / "LIVE_ECOSYSTEM_MIRROR.json",
        ROOT / "registry" / "LIVE_ECOSYSTEM_MIRROR.md",
        ROOT / "registry" / "SOLVED_AND_ATLAS_BRIDGE.md",
        ROOT / "README.md",
    )
    before = {path: path.read_bytes() for path in mirror_paths}

    monkeypatch.setattr(
        ls,
        "fetch_repo_live_state",
        lambda rec, *, offline, token: {
            "slug": rec["slug"],
            "repository": rec["repository"],
            "sync_status": "API_ERROR",
            "error": "HTTPError: 500",
        },
    )

    with pytest.raises(RuntimeError, match="preserving the previous mirror"):
        ls.run_sync(ROOT, offline=False, token=None)

    assert {path: path.read_bytes() for path in mirror_paths} == before


def test_build_site_wcag_and_all_tiers_and_endpoints() -> None:
    rc = bs.main()
    assert rc == 0
    html_txt = (ROOT / "build" / "site" / "index.html").read_text(encoding="utf-8")
    assert 'class="skip-link"' in html_txt
    assert "0TH-2026-013" in html_txt
    assert "0TH-BUILD-010" in html_txt
    assert "0TH-DISC-012" in html_txt
    assert "Solved Sub-Conjectures" in html_txt
    assert "Live Upstream Ecosystem Mirror" in html_txt
    for fname in (
        "PAPERS.json",
        "BUILD_PAPERS.json",
        "LAWS_AND_DISCOVERIES.json",
        "SOLVED_AND_ATLAS_BRIDGE.json",
        "LIVE_ECOSYSTEM_MIRROR.json",
    ):
        assert (ROOT / "build" / "site" / "registry" / fname).is_file()


def test_metamorphic_sync_idempotence() -> None:
    """Metamorphic idempotence check (B14): verify_archive.py --sync leaves tracked outputs byte-identical."""
    before = (ROOT / "CHECKSUMS.sha256").read_bytes()
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify_archive.py"), "--sync"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    after = (ROOT / "CHECKSUMS.sha256").read_bytes()
    assert before == after


@given(payload=st.binary(min_size=1, max_size=4096))
@settings(max_examples=80, derandomize=True, deadline=None)
def test_property_sha256_file_matches_hashlib(tmp_path_factory: pytest.TempPathFactory, payload: bytes) -> None:
    """Hypothesis property-based test (B10) & differential oracle (B11) for sha256_file."""
    p = tmp_path_factory.mktemp("hashprop") / "blob.bin"
    p.write_bytes(payload)
    assert va.sha256_file(p) == hashlib.sha256(payload).hexdigest()


def test_negative_and_mutation_tampered_digest_and_axiom_killed() -> None:
    """Negative & mutation testing (B06, B13): mutated axiom allowlist and mutated digests are rejected."""
    mutated_axioms = {"propext", "Classical.choice", "Quot.sound", "sorryAx"}
    assert not mutated_axioms.issubset(va.ALLOWED_AXIOMS)

    first_line = (ROOT / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines()[0]
    digest, rel = first_line.split("  ", 1)
    mutated_digest = ("0" if digest[0] != "0" else "1") + digest[1:]
    assert va.sha256_file(ROOT / rel) == digest
    assert va.sha256_file(ROOT / rel) != mutated_digest


def test_prose_counts_guards_hardening_index_and_colon_format(tmp_path: Path) -> None:
    """Regression guard: check_prose_counts catches drift in HARDENING_INDEX.md and colon-format Tier counts."""
    assert "HARDENING_INDEX.md" in va.COUNT_GUARDED_FILES
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "architecture.md").write_text(
        "Tier I: 18 Standalone Preprints\n`34` submodules\n",
        encoding="utf-8",
    )
    (tmp_path / "HARDENING_INDEX.md").write_text(
        "**45 public research entries** and **34 submodules**\n",
        encoding="utf-8",
    )
    issues = va.check_prose_counts(tmp_path, total=48, pcount=19, bcount=17, dcount=12, subcount=35)
    joined = "\n".join(issues)
    assert "docs/architecture.md:1" in joined and "Tier I" in joined
    assert "HARDENING_INDEX.md:1" in joined and "public research entries" in joined
    assert "HARDENING_INDEX.md:1" in joined and "pinned submodules" in joined


def test_anti_lts_40pt_hardening_invariants() -> None:
    """Rule R7 10-class / 40-point Anti-LTS hardening gate across registries, SWHIDs, axioms, and ledger."""
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "anti_lts_40pt_audit.py"), "--check", "--json"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["passed"] is True
    assert payload["classes_passed"] == payload["classes_total"] == 10
    assert payload["failures"] == []
