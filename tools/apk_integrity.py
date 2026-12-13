#!/usr/bin/env python3
"""Read-only APK/ZIP integrity inventory. Never modifies or executes the APK."""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

LOCAL_HEADER = b"PK\\x03\\x04"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(path)
    size = path.stat().st_size
    good, bad = [], []
    with zipfile.ZipFile(path) as archive, path.open("rb") as stream:
        entries = archive.infolist()
        for entry in entries:
            offset = entry.header_offset
            stream.seek(offset)
            (good if stream.read(4) == LOCAL_HEADER else bad).append(entry)
        manifest = next((e for e in entries if e.filename == "AndroidManifest.xml"), None)
        dex = [e.filename for e in entries if e.filename.endswith(".dex")]
        return {
            "file": path.name,
            "size_bytes": size,
            "sha256": sha256(path),
            "zip_entries": len(entries),
            "valid_local_headers": len(good),
            "invalid_local_headers": len(bad),
            "manifest_present": manifest is not None,
            "manifest_local_header_valid": manifest in good if manifest else False,
            "dex_entries": dex,
            "bad_entry_examples": [
                {"name": e.filename, "offset": e.header_offset} for e in bad[:50]
            ],
            "archive_test": "passed" if not bad else "failed",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    parser.add_argument("--json", type=Path, help="Optional JSON output path")
    args = parser.parse_args()
    result = inspect(args.apk)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.json:
        args.json.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    return 0 if result["archive_test"] == "passed" else 2


if __name__ == "__main__":
    raise SystemExit(main())
