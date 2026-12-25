"""Validate local assets and collect the public website in _site/."""

import json
import shutil
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    data = json.loads((root / "data.json").read_text(encoding="utf-8"))
    assets = {item["src"] for item in data["media"]}
    assets.update(data.get("covers", {}).values())
    files = {"index.html", "data.json"} | assets

    # Check before replacing the previous build. Paths stay relative so the
    # website works at https://youthgy.github.io/Cassidy/ as well as locally.
    for name in sorted(files):
        path = Path(name)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"Expected a relative website path: {name}")
        source = root / path
        if not source.resolve().is_relative_to(root) or not source.is_file():
            raise ValueError(f"Missing or invalid website file: {name}")
        if source.stat().st_size >= 100 * 1024 * 1024:
            raise ValueError(f"File must be smaller than 100 MiB: {name}")

    output = root / "_site"
    if output.exists():
        shutil.rmtree(output)
    output.mkdir()
    for name in sorted(files):
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / name, target)
    (output / ".nojekyll").touch()
    size = sum((output / name).stat().st_size for name in files)
    print(f"Prepared {len(files)} files + .nojekyll ({size / 2**20:.1f} MiB) in {output}")


if __name__ == "__main__":
    main()
