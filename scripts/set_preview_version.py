#!/usr/bin/env python3
"""Set Android build metadata and synchronize the next-build registry, without building."""

import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def synchronize(build, version, check=False):
    if not isinstance(build, int) or build < 1:
        raise ValueError("Use a positive Android build number")
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-(?:alpha|beta)\.[1-9]\d*)?", version):
        raise ValueError("Use a semantic app version")

    source_path = ROOT / "mobile/preview.json"
    registry_path = ROOT / "docs/references/preview-sequence.json"
    source = json.loads(source_path.read_text())
    registry = json.loads(registry_path.read_text())
    minimum_build = max(
        int(registry.get("next_version", "001")),
        max(
            (int(item["version"]) + 1 for item in registry.get("versions", [])),
            default=1,
        ),
    )
    if build < minimum_build:
        raise ValueError(f"Build number must be at least {minimum_build}")

    values = {source_path: {**source, "build": build, "version": version}}
    registry["next_version"] = f"{build:03d}"
    registry["metadata_source"] = "../../mobile/preview.json"
    values[registry_path] = registry

    for name in ("package.json", "package-lock.json"):
        path = ROOT / "mobile" / name
        data = json.loads(path.read_text())
        data["version"] = version
        if "packages" in data:
            data["packages"][""]["version"] = version
        values[path] = data

    for path, data in values.items():
        if check:
            if json.loads(path.read_text()) != data:
                raise ValueError(f"Metadata drift: {path.relative_to(ROOT)}")
        else:
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    source = json.loads((ROOT / "mobile/preview.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--build", "--sequence", dest="build", type=int, default=source["build"]
    )
    parser.add_argument("--version", default=source["version"])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    synchronize(args.build, args.version, args.check)
    print("Preview metadata checked" if args.check else "Preview metadata synchronized; no build performed")
