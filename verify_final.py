#!/usr/bin/env python3
"""Fail-closed verification for the published partial audit."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED_REPOSITORY = "MachineLearning-Nerd/icml26-minimal-weight-perturbations-deep-networks"
CANONICAL_NAME = "MachineLearning-Nerd"
CANONICAL_EMAIL = "MachineLearning-Nerd@users.noreply.github.com"
EXPECTED_COMMIT_COUNT = 9
EXPECTED_OVERALL_VERDICT = "PARTIAL_CLAIM_1_TOY_CLAIMS_2_TO_6_UNSTARTED"
EXPECTED_STATUSES = {
    "C1": "TOY_FINITE_AUDIT",
    "C2": "UNSTARTED",
    "C3": "UNSTARTED",
    "C4": "UNSTARTED",
    "C5": "UNSTARTED",
    "C6": "UNSTARTED",
}
EXPECTED_HASHES = {
    "README.md": "5855a9076147eed6c91d2c13b794394d9324f9ca64501e15b258d3eba2b61581",
    "STATUS.md": "1cfe8798accb160a667f892689120f734a0f47431ecd70656c40708a530fb9d1",
    "REPORT.md": "bbeeb0ece227d7d401bd9bd63c1e7e1df55616b8337ff9fdbdcc52c2f9f98ca2",
    "claims.json": "8d144c4f59d3ae04cc43295cca44c3e25880c250bd5c7f05ac4f59f1e1b7ea51",
    "reproduction_verdicts.json": "4f411e85732f0ea2fda2e3b90e9fbbd911da550cef0c634bb09bd9afb014fa73",
    "AUTONOMOUS_STATE.json": "416f6a50555da430e598c6b100a610737a3b2bf07e752dbf83fb1b411a065b6d",
}


def command(*args: str) -> str:
    result = subprocess.run(args, cwd=ROOT, check=True, capture_output=True, text=True)
    return result.stdout


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    failures: list[str] = []
    origin = command("git", "config", "--get", "remote.origin.url").strip()
    if EXPECTED_REPOSITORY not in origin:
        failures.append(f"unexpected origin: {origin}")

    local_branches = set(command("git", "for-each-ref", "--format=%(refname)", "refs/heads").splitlines())
    if local_branches != {"refs/heads/main"}:
        failures.append(f"local branches are {sorted(local_branches)}")
    remote_branches = set(command("git", "for-each-ref", "--format=%(refname)", "refs/remotes/origin").splitlines())
    if remote_branches - {"refs/remotes/origin/HEAD", "refs/remotes/origin/main"}:
        failures.append(f"unexpected remote branches: {sorted(remote_branches)}")
    backup_refs = command("git", "for-each-ref", "--format=%(refname)", "refs/original").splitlines()
    if backup_refs:
        failures.append(f"backup refs remain: {backup_refs}")

    commits = command("git", "rev-list", "main").splitlines()
    if len(commits) != EXPECTED_COMMIT_COUNT:
        failures.append(f"expected {EXPECTED_COMMIT_COUNT} commits, found {len(commits)}")
    if command("git", "rev-parse", "main") != command("git", "rev-parse", "origin/main"):
        failures.append("main and origin/main differ")
    for commit in commits:
        identity = command("git", "show", "-s", "--format=%an%n%ae%n%cn%n%ce", commit).splitlines()
        if identity != [CANONICAL_NAME, CANONICAL_EMAIL, CANONICAL_NAME, CANONICAL_EMAIL]:
            failures.append(f"non-canonical identity at {commit[:12]}")
            break
    if "co-authored-by:" in command("git", "log", "main", "--format=%B").lower():
        failures.append("co-author trailer found")

    manifest = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())
    for relative in manifest["required_audit_files"]:
        if not (ROOT / relative).is_file():
            failures.append(f"missing audit file: {relative}")

    claims = json.loads((ROOT / "claims.json").read_text())
    if claims.get("repository") != EXPECTED_REPOSITORY:
        failures.append("claims repository marker is wrong")
    if claims.get("overall_verdict") != EXPECTED_OVERALL_VERDICT:
        failures.append("claims overall verdict is wrong")
    if (
        claims.get("publication_allowed") is not False
        or claims.get("score_claim") is not False
        or claims.get("official_author_endorsement") is not False
    ):
        failures.append("claims publication boundary is wrong")
    statuses = {claim["id"]: claim["status"] for claim in claims["claims"]}
    if statuses != EXPECTED_STATUSES:
        failures.append(f"unexpected claim statuses: {statuses}")
    if len(claims["claims"]) != 6:
        failures.append("claim ledger does not contain six claims")

    summary = json.loads((ROOT / "outputs/claim1_minimal_perturbation/summary.json").read_text())
    if summary.get("verdict") != "toy":
        failures.append(f"unexpected Claim 1 summary verdict: {summary.get('verdict')}")
    if not summary.get("all_exact_residual_below_1e-10"):
        failures.append("Claim 1 exact residual check is not recorded as passing")
    if not summary.get("all_independent_agreement_below_1e-10"):
        failures.append("Claim 1 independent agreement check is not recorded as passing")
    if not summary.get("all_wrong_formula_residual_above_1e-3"):
        failures.append("Claim 1 wrong-formula control is not recorded as rejected")
    if not summary.get("all_rank_deficient_targets_infeasible"):
        failures.append("Claim 1 rank-deficient control is not recorded as rejected")

    for item in manifest["content_addressed_artifacts"]:
        path = ROOT / item["path"]
        if not path.is_file():
            failures.append(f"missing evidence artifact: {item['path']}")
        elif sha256(path) != item["sha256"]:
            failures.append(f"evidence hash mismatch: {item['path']}")
    manifest_hashes = {
        item["path"]: item["sha256"]
        for item in manifest["content_addressed_artifacts"]
        if item["path"] in EXPECTED_HASHES
    }
    for relative, expected in EXPECTED_HASHES.items():
        if expected == "PENDING":
            failures.append(f"pending dossier hash: {relative}")
        elif manifest_hashes.get(relative) != expected:
            failures.append(f"dossier manifest hash mismatch: {relative}")
        elif sha256(ROOT / relative) != expected:
            failures.append(f"dossier hash mismatch: {relative}")

    source_sums = {}
    for line in (ROOT / "evidence/source/SHA256SUMS").read_text().splitlines():
        expected, relative = line.split(maxsplit=1)
        source_sums[relative] = expected
    for relative in ("arxiv_source.tar.gz", "paper.pdf"):
        path = ROOT / "evidence/source" / relative
        if source_sums.get(relative) != sha256(path):
            failures.append(f"source checksum mismatch: {relative}")

    readme = (ROOT / "README.md").read_text()
    for marker in [
        "CLAIM_EVIDENCE.md",
        "SOURCE_AUDIT.md",
        "BRANCH_AUDIT.md",
        "CITATION.cff",
        "AUTHOR_THANK_YOU.md",
        "reproduction_verdicts.json",
        "AUTONOMOUS_STATE.json",
        "publication_allowed",
        "verify_final.py",
    ]:
        if marker not in readme:
            failures.append(f"README missing dossier marker: {marker}")
    branch_audit = (ROOT / "BRANCH_AUDIT.md").read_text()
    if "| `main` |" not in branch_audit or "no `orx/*`" not in branch_audit:
        failures.append("branch audit does not record the main-only history")

    state = json.loads((ROOT / "AUTONOMOUS_STATE.json").read_text())
    if state.get("repository") != EXPECTED_REPOSITORY:
        failures.append("autonomous state repository marker is wrong")
    if state.get("overall_verdict") != EXPECTED_OVERALL_VERDICT:
        failures.append("autonomous state overall verdict is wrong")
    if (
        state.get("publication_allowed") is not False
        or state.get("score_claim") is not False
        or state.get("official_author_endorsement") is not False
        or state.get("branch_count") != 1
    ):
        failures.append("autonomous state publication boundary is wrong")
    if state.get("canonical_identity", {}).get("email") != CANONICAL_EMAIL:
        failures.append("autonomous state does not record canonical email")

    reproduction = json.loads((ROOT / "reproduction_verdicts.json").read_text())
    if reproduction.get("repository") != EXPECTED_REPOSITORY:
        failures.append("reproduction repository marker is wrong")
    if reproduction.get("overall_verdict") != EXPECTED_OVERALL_VERDICT:
        failures.append("reproduction overall verdict is wrong")
    if (
        reproduction.get("publication_allowed") is not False
        or reproduction.get("score_claim") is not False
        or reproduction.get("official_author_endorsement") is not False
    ):
        failures.append("reproduction publication boundary is wrong")
    reproduction_statuses = {
        claim["id"]: claim["status"] for claim in reproduction.get("claims", [])
    }
    if reproduction_statuses != EXPECTED_STATUSES:
        failures.append(f"reproduction statuses are {reproduction_statuses}")

    result = {
        "passed": not failures,
        "failures": failures,
        "repository": EXPECTED_REPOSITORY,
        "commit_count": len(commits),
        "claim_statuses": statuses,
        "evidence_artifacts": len(manifest["content_addressed_artifacts"]),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
