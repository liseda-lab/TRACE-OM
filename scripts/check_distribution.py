#!/usr/bin/env python3
"""Check wheel/sdist release boundaries and record their immutable hashes."""

from __future__ import annotations

import argparse
import configparser
import hashlib
import json
import tarfile
import zipfile
from email.parser import BytesParser
from pathlib import Path, PurePosixPath

REQUIRED = {
    "trace_om/__init__.py",
    "trace_om/default_config.yaml",
    "trace_om/decisions/runtime.json",
    "trace_om/native/score.py",
    "trace_om/acceptance/model.py",
    "trace_om/tracks/builtin/anatomy.yaml",
    "trace_om/tracks/builtin/biokg.yaml",
    "trace_om/tracks/builtin/bioml_hf.yaml",
    "trace_om/tracks/builtin/bioml_zenodo.yaml",
    "trace_om/tracks/builtin/conference.yaml",
    "trace_om/tracks/builtin/diso.yaml",
    "trace_om/tracks/builtin/oaei_kg.yaml",
    "trace_om_inspect/cli.py",
    "trace_om_inspect/service.py",
    "trace_om_inspect/static/index.html",
    "trace_om_inspect/static/browse/index.html",
    "trace_om_inspect/static/library/index.html",
}
FORBIDDEN = (
    "trace_om/repair/",
    "trace_om/experiments/",
    "trace_om_inspect/study/",
    "trace_om_inspect/bundles.py",
    "trace_om_inspect/helpers.py",
    "study_visualizer_runtime/",
    "explanations_visualizer/src/study/",
    "explanations_visualizer/src/components/study/",
    "explanations_visualizer/src/components/admin/",
    "deploy/",
    "tools/",
    "specs/",
    "data/",
    ".agents/",
    ".codex/",
    "docs/archive/",
    "docs/verification/",
    "release/evidence/",
)


def check(path):
    path = Path(path)
    if path.suffix == ".whl":
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            metadata_path = next(n for n in names if n.endswith(".dist-info/METADATA"))
            metadata = BytesParser().parsebytes(archive.read(metadata_path))
            entrypoints = configparser.ConfigParser()
            entrypoints.read_string(
                archive.read(metadata_path.replace("METADATA", "entry_points.txt")).decode()
            )
            if set(entrypoints["console_scripts"]) != {
                "trace",
                "trace-eval",
                "bioml-eval",
                "trace-inspect",
            }:
                raise ValueError("Unexpected console entrypoints")
            if any(n.startswith("explanations_visualizer/") for n in names):
                raise ValueError("Wheel must contain the built UI, not frontend source")
    elif path.name.endswith(".tar.gz"):
        with tarfile.open(path, "r:gz") as archive:
            members = [m for m in archive.getmembers() if m.isfile()]
            names = [
                str(PurePosixPath(m.name).relative_to(PurePosixPath(m.name).parts[0]))
                for m in members
            ]
            member = next(
                m for m in members if m.name.count("/") == 1 and m.name.endswith("/PKG-INFO")
            )
            metadata = BytesParser().parsebytes(archive.extractfile(member).read())
            source_required = {
                "scripts/build_frontend.py",
                "docs/local-tool.md",
                "explanations_visualizer/package-lock.json",
                "explanations_visualizer/src/app/page.tsx",
            }
            if not source_required.issubset(names):
                raise ValueError("Source distribution lacks the documented UI build inputs")
    else:
        raise ValueError(f"Unsupported artifact: {path}")
    missing = REQUIRED - set(names)
    forbidden = [
        n
        for n in names
        if n.startswith(FORBIDDEN)
        or n.endswith((".pyc", "/AGENTS.md", ".tsbuildinfo"))
        or any(
            part in PurePosixPath(n).parts
            for part in (
                "__pycache__",
                "node_modules",
                ".next",
                "test-results",
                "playwright-report",
            )
        )
        or any(
            n.startswith(prefix + route + "/")
            for prefix in ("trace_om_inspect/static/", "explanations_visualizer/src/app/")
            for route in ("admin", "participate", "legacy")
        )
    ]
    if missing or forbidden:
        raise ValueError(
            f"Invalid distribution: missing={sorted(missing)}, forbidden={forbidden[:20]}"
        )
    if metadata["Name"].lower().replace("_", "-") != "trace-om":
        raise ValueError("Unexpected project name")
    if not any("license" in n.lower() for n in names):
        raise ValueError("Distribution has no license file")
    extras = set(metadata.get_all("Provides-Extra", []))
    if "viz" not in extras or extras & {"repair", "study"}:
        raise ValueError("Unfinished product extras must not be published")
    if not any(
        n.startswith("trace_om_inspect/static/_next/static/") and n.endswith(".js") for n in names
    ):
        raise ValueError("Distribution lacks the compiled frontend scripts")
    return {
        "path": path.name,
        "version": metadata["Version"],
        "files": len(names),
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    artifacts = sorted([*args.dist.glob("*.whl"), *args.dist.glob("*.tar.gz")])
    if len(artifacts) != 2 or len(list(args.dist.glob("*.whl"))) != 1:
        raise ValueError("Expected exactly one wheel and one sdist in distribution directory")
    result = {"status": "passed", "artifacts": [check(p) for p in artifacts]}
    if len({r["version"] for r in result["artifacts"]}) != 1:
        raise ValueError("Wheel and sdist versions differ")
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
