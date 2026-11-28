"""Idempotently publish explicitly authorized independent contribution issues.

Default is a local dry run. No contributors are assigned and no issue is closed.
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REPO = "leotrek/eo-models"
FOUNDATION_REF = "foundation/independent-contributions"
DIRECTORY = ROOT / "docs/contribution-issues"
HEADINGS = [
    "Background and motivation",
    "Objective",
    "Implementation location",
    "Technical requirements",
    "Reference datasets or models",
    "Acceptance criteria",
    "Testing requirements",
    "Documentation requirements",
    "Expected deliverables",
    "Independence requirements",
    "Out of scope",
    "References",
]
CATEGORY_LABELS = ["model", "dataset", "optimization", "inference", "benchmark"]
TECHNICAL_LABELS = [
    "wildfire",
    "classification",
    "segmentation",
    "forecasting",
    "multispectral",
    "thermal",
    "data-fusion",
    "pytorch",
    "onnx",
    "tensorrt",
    "quantization",
    "pruning",
    "knowledge-distillation",
    "raspberry-pi",
    "nvidia-jetson",
    "energy-efficiency",
    "edge-computing",
    "space-computing",
]
DIFFICULTY_LABELS = ["beginner", "intermediate", "advanced"]
GENERAL_LABELS = ["enhancement", "help wanted", "documentation", "testing", "good first issue"]


def gh(*args: str) -> str:
    result = subprocess.run(["gh", *args], cwd=ROOT, text=True, capture_output=True, check=True)
    return result.stdout.strip()


def entries() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = json.loads((DIRECTORY / "manifest.json").read_text())
    if len(records) != 15 or len({entry["path"] for entry in records}) != 15:
        raise ValueError("Expected exactly 15 isolated contribution directories")
    if len({entry["key"] for entry in records}) != 15:
        raise ValueError("Stable issue identities must be unique")
    for entry in records:
        body = (ROOT / entry["draft"]).read_text()
        for heading in HEADINGS:
            if f"## {heading}\n" not in body:
                raise ValueError(f"{entry['key']}: missing {heading}")
        if entry["marker"] not in body or body.count("- [ ]") < 10:
            raise ValueError("Issue must have stable identity and detailed acceptance criteria")
        if not (ROOT / entry["path"] / "README.md").is_file():
            raise ValueError("Contribution reservation must exist")
        if "good first issue" in entry["labels"]:
            raise ValueError("End-to-end contribution issues are not good first issues")
        if "must not depend on another open GitHub issue" not in body:
            raise ValueError("Independent start requirement missing")
        if not entry["requirements"] or not entry["references"]:
            raise ValueError("Detailed requirements and verified references are required")
    return records


def matching_issue(entry: dict[str, Any], issues: list[dict[str, Any]]) -> dict[str, Any] | None:
    matches = [
        issue
        for issue in issues
        if entry["marker"] in (issue.get("body") or "") or issue["title"] == entry["title"]
    ]
    if len(matches) > 1:
        raise ValueError(f"Ambiguous duplicate issues for {entry['key']}; maintainer review needed")
    return matches[0] if matches else None


def update_links(records: list[dict[str, Any]], published: list[dict[str, Any]]) -> None:
    lines = [
        "# Independent contribution roadmap",
        "",
        "The foundation and synthetic reference are implemented. All contributions below",
        "are **planned**, not implemented. Every issue can proceed independently and owns",
        "its own implementation, adapters, dependencies, config, tests, docs and examples.",
        "No issue depends on another unfinished issue or another LeoTrek repository.",
        "",
        "| Contribution | Directory | GitHub issue | Milestone |",
        "| --- | --- | --- | --- |",
    ]
    for entry, remote in zip(records, published, strict=True):
        lines.append(
            f"| {entry['title'].removeprefix('Implement ')} | `{entry['path']}/` | "
            f"[#{remote['number']}]({remote['url']}) | {entry['milestone']} |"
        )
        directory = ROOT / entry["path"]
        relative = "../" * len(Path(entry["path"]).parts)
        (directory / "README.md").write_text(
            f"# {entry['title'].removeprefix('Implement ')}\n\n"
            f"Status: **reserved; not implemented**.\n\n"
            f"Contribution: [#{remote['number']}: {entry['title']}]({remote['url']}).\n\n"
            f"Implement this complete independent {entry['kind']} contribution in "
            f"`{entry['path']}/`. Include your own adapters/reference models, dependencies, "
            "configuration, tests, documentation and examples. No other unfinished issue, "
            "neighboring contribution or LeoTrek repository is required.\n\n"
            f"See the [contribution guide]({relative}docs/contribution-guide.md) and "
            f"[template]({relative}templates/{entry['kind']}/README.md).\n"
        )
    lines += [
        "",
        "All five thematic milestones may progress simultaneously. No contributors are assigned",
        "by initialization. Optimization/inference/benchmark work uses existing public or locally",
        "generated models; model work includes its own complete data-to-prediction pipeline.",
        "",
        "Implemented: lightweight core contracts, validation, artifact integrity, CLI, templates,",
        "isolated contribution CI and examples/reference-model. Production models, optimization",
        "techniques and hardware benchmark runners remain unimplemented. No scheduling,",
        "orchestration, split/distributed computing or proprietary platform behavior is included.",
        "",
        "See [verified references](references.md) and "
        "[publication records](contribution-issues/published.json).",
    ]
    (ROOT / "docs/roadmap.md").write_text("\n".join(lines) + "\n")


def publish(records: list[dict[str, Any]]) -> None:
    gh("auth", "status")
    repo = json.loads(
        gh("repo", "view", REPO, "--json", "nameWithOwner,hasIssuesEnabled,viewerPermission")
    )
    if repo["nameWithOwner"] != REPO or not repo["hasIssuesEnabled"]:
        raise ValueError("Wrong repository or issues disabled")
    if repo["viewerPermission"] not in {"ADMIN", "MAINTAIN", "WRITE"}:
        raise ValueError("Write permission is required")
    # Ensure contributors can access the already implemented contracts before issue publication.
    for path in [
        "src/eo_models/core/metadata.py",
        "src/eo_models/core/artifacts.py",
        "schemas/dataset.schema.json",
        "examples/reference-model/pyproject.toml",
    ]:
        gh("api", f"repos/{REPO}/contents/{path}?ref={FOUNDATION_REF}", "--jq", ".sha")
    issues = json.loads(
        gh(
            "issue",
            "list",
            "--repo",
            REPO,
            "--state",
            "all",
            "--limit",
            "1000",
            "--json",
            "number,title,body,url,state,assignees",
        )
    )
    # Inspect every match before any mutation; ambiguous legacy scopes never auto-close.
    for entry in records:
        match = matching_issue(entry, issues)
        if match and entry["marker"] not in (match.get("body") or ""):
            raise ValueError(
                f"Legacy issue #{match['number']} requires consolidation review; "
                "no active issue will be closed or overwritten automatically"
            )
    labels = {
        label["name"]
        for label in json.loads(
            gh("label", "list", "--repo", REPO, "--limit", "1000", "--json", "name")
        )
    }
    for label in CATEGORY_LABELS + TECHNICAL_LABELS + DIFFICULTY_LABELS + GENERAL_LABELS:
        if label not in labels:
            color = (
                "1d76db"
                if label in CATEGORY_LABELS
                else "5319e7"
                if label in DIFFICULTY_LABELS
                else "0e8a16"
            )
            gh(
                "label",
                "create",
                label,
                "--repo",
                REPO,
                "--color",
                color,
                "--description",
                f"{label}: independent EO AI contribution",
            )
            labels.add(label)
    pages = json.loads(
        gh("api", "--paginate", "--slurp", f"repos/{REPO}/milestones?state=all&per_page=100")
    )
    milestones = {item["title"]: item for page in pages for item in page}
    for title in dict.fromkeys(entry["milestone"] for entry in records):
        if title not in milestones:
            data = json.loads(
                gh(
                    "api",
                    f"repos/{REPO}/milestones",
                    "-f",
                    f"title={title}",
                    "-f",
                    "description=Independent complete contributions; "
                    "may progress simultaneously with every other thematic milestone.",
                )
            )
            milestones[title] = data
    published = []
    for entry in records:
        issue = matching_issue(entry, issues)
        if issue:
            url = issue["url"]
        else:
            url = gh(
                "issue",
                "create",
                "--repo",
                REPO,
                "--title",
                entry["title"],
                "--body-file",
                str(ROOT / entry["draft"]),
                "--label",
                ",".join(entry["labels"]),
                "--milestone",
                entry["milestone"],
            )
        actual = json.loads(
            gh(
                "issue",
                "view",
                url,
                "--repo",
                REPO,
                "--json",
                "number,title,body,url,labels,milestone,state,assignees",
            )
        )
        if (
            actual["title"] != entry["title"]
            or actual["body"].strip() != (ROOT / entry["draft"]).read_text().strip()
        ):
            raise ValueError(
                f"Remote issue content differs for {url}; review rather than overwrite"
            )
        if not set(entry["labels"]).issubset({label["name"] for label in actual["labels"]}):
            raise ValueError(f"Missing issue labels: {url}")
        if actual["milestone"]["title"] != entry["milestone"]:
            raise ValueError(f"Incorrect milestone: {url}")
        published.append(
            dict(
                key=entry["key"],
                path=entry["path"],
                number=actual["number"],
                url=actual["url"],
                title=actual["title"],
                milestone=entry["milestone"],
                labels=entry["labels"],
            )
        )
        (DIRECTORY / "published.json").write_text(json.dumps(published, indent=2) + "\n")
        if issue is None:
            issues.append(actual)
        print(f"Verified #{actual['number']}: {actual['url']}", flush=True)
    if len({item["number"] for item in published}) != 15:
        raise ValueError("Expected 15 distinct verified issues")
    update_links(records, published)
    print("Verified all 15 independent issues, labels, milestones and roadmap links")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    records = entries()
    if args.publish:
        publish(records)
    else:
        for entry in records:
            print(f"{entry['title']} -> {entry['path']} [{entry['milestone']}]")
        print("Dry run: 15 complete drafts verified; no GitHub mutations")


if __name__ == "__main__":
    main()
