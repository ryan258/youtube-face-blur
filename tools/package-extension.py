#!/usr/bin/env python3
"""Build the Chrome Web Store ZIP from the local Thumbnail Face Blur source."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path for the extension ZIP")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_text())
    model_manifest = ROOT / "models/tiny_face_detector_model-weights_manifest.json"
    model = json.loads(model_manifest.read_text())
    model_shards = {f"models/{shard}" for group in model for shard in group["paths"]}

    payload = {
        "manifest.json", "content.js", "face-api.min.js",
        "popup.html", "popup.css", "popup.js",
        "LICENSE", "PRIVACY.md", "THIRD-PARTY-NOTICES.md",
        model_manifest.relative_to(ROOT).as_posix(),
        *model_shards,
        *manifest["icons"].values(),
        *(file.relative_to(ROOT).as_posix() for file in (ROOT / "licenses").glob("*.txt")),
    }
    referenced = {
        manifest["action"]["default_popup"],
        *manifest["action"]["default_icon"].values(),
        *(script for entry in manifest["content_scripts"] for script in entry["js"]),
        *(file for entry in manifest["web_accessible_resources"] for file in entry["resources"]),
    }
    if missing := referenced - payload:
        raise SystemExit(f"Manifest files missing from package list: {sorted(missing)}")
    if not any(name.startswith("licenses/") for name in payload):
        raise SystemExit("Third-party license files are missing.")
    for name in payload:
        path = ROOT / name
        if not path.is_file() or not path.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Missing or invalid package file: {name}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(payload):
            entry = ZipInfo(name)
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes(), compresslevel=9)
    with ZipFile(args.output) as archive:
        if archive.testzip() or set(archive.namelist()) != payload:
            raise SystemExit(f"Could not verify {args.output}")
    print(f"Thumbnail Face Blur {manifest['version']} · {len(payload)} files · {args.output}")


if __name__ == "__main__":
    main()
