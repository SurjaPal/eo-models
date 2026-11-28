"""Discover changed independent projects and execute each in a private virtualenv.

Each implemented contribution supplies ci.json; no central list is maintained.
This script executes PR code without secrets, like tests, and never uses a shell.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
import venv
from pathlib import Path, PurePosixPath
from typing import Any

ROOTS = {"models": 3, "datasets": 3, "optimization": 2, "inference": 2, "benchmarks": 2}


def contribution_root(path: str) -> str | None:
    parts = PurePosixPath(path).parts
    if ".." in parts or PurePosixPath(path).is_absolute():
        raise ValueError("Unsafe contribution path")
    if parts[:2] == ("examples", "reference-model"):
        return "examples/reference-model"
    if parts and parts[0] in ROOTS and len(parts) > ROOTS[parts[0]]:
        return "/".join(parts[: ROOTS[parts[0]]])
    return None


def discover(paths: list[str], repository: Path) -> list[dict[str, str]]:
    affected = {root for path in paths if (root := contribution_root(path))}
    if any(
        path.startswith(("src/eo_models/", "schemas/"))
        or path in {"scripts/contributions.py", "pyproject.toml"}
        for path in paths
    ):
        affected.update(
            str(p.parent.relative_to(repository))
            for p in repository.rglob("ci.json")
            if contribution_root(str(p.relative_to(repository)))
        )
    result = []
    for root in sorted(affected):
        directory = repository / root
        if not directory.exists():
            continue  # Entire contribution removed.
        manifest = directory / "ci.json"
        if not manifest.exists():
            implementation_changed = any(
                contribution_root(path) == root and Path(path).suffix not in {".md", ".rst"}
                for path in paths
            )
            if implementation_changed:
                raise ValueError(f"{root}: implemented contributions must supply ci.json")
            continue  # README-only reservation, not an implementation.
        config = json.loads(manifest.read_text())
        version = config.get("python", "3.13")
        if version not in {"3.11", "3.12", "3.13", "3.14"}:
            raise ValueError(f"{root}: unsupported CI Python {version}")
        result.append({"path": root, "python": version})
    return result


def local_path(directory: Path, value: str) -> Path:
    result = (directory / value).resolve()
    if not result.is_relative_to(directory.resolve()):
        raise ValueError("Manifest paths must stay within the contribution")
    if not result.exists():
        raise ValueError(f"Missing contribution path: {value}")
    return result


def execute(directory: Path, repository: Path) -> None:
    root = contribution_root(str(directory.relative_to(repository)) + "/ci.json")
    if root != str(directory.relative_to(repository)):
        raise ValueError("Not a contribution directory")
    config: dict[str, Any] = json.loads((directory / "ci.json").read_text())
    requirements = config.get("requirements", [])
    test_paths = config.get("test_paths", ["tests"])
    if not isinstance(requirements, list) or not all(isinstance(x, str) for x in requirements):
        raise ValueError("requirements must be a list of local manifest paths")
    if not isinstance(test_paths, list) or not test_paths:
        raise ValueError("test_paths must be a nonempty list")
    for item in requirements + test_paths:
        local_path(directory, item)
    smoke = config.get("smoke", [])
    if not isinstance(smoke, list) or not all(isinstance(x, str) for x in smoke):
        raise ValueError("smoke must be an argv array, never a shell command")
    with tempfile.TemporaryDirectory(prefix="eo-contribution-") as temporary:
        environment = Path(temporary) / "venv"
        venv.EnvBuilder(with_pip=True).create(environment)
        bin_dir = environment / ("Scripts" if os.name == "nt" else "bin")
        python = str(bin_dir / ("python.exe" if os.name == "nt" else "python"))
        env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ.get("PATH", ""))
        env.pop("PYTHONPATH", None)

        def run(args: list[str]) -> None:
            subprocess.run(args, cwd=directory, env=env, check=True)

        run([python, "-m", "pip", "install", str(repository)])
        # Every contribution supplies its own test dependencies; no global ML environment.
        for manifest in requirements:
            run([python, "-m", "pip", "install", "-r", manifest])
        if config.get("install_project", False):
            run([python, "-m", "pip", "install", "."])
        run([python, "-m", "pytest", *test_paths, "-m", "not hardware"])
        if smoke:
            run(smoke)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--run", type=Path)
    args = parser.parse_args()
    repository = Path(__file__).resolve().parents[1]
    if args.run:
        directory = args.run.resolve()
        execute(directory, repository)
        return
    if args.base and set(args.base) != {"0"}:
        command = ["git", "diff", "--name-only", "-z", args.base, args.head]
    else:
        command = ["git", "ls-tree", "-r", "--name-only", "-z", args.head]
    paths = subprocess.check_output(command, cwd=repository).decode().split("\0")
    print(json.dumps({"include": discover([p for p in paths if p], repository)}))


if __name__ == "__main__":
    main()
