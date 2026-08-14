#!/usr/bin/env python3
"""Read-only manifest for directories, files, ZIP-family and TAR-family archives."""

from __future__ import annotations

import argparse
import hashlib
import json
import plistlib
import stat
import tarfile
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath


def iso_time(value: float) -> str:
    return datetime.fromtimestamp(value, tz=timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def unsafe_name(name: str) -> bool:
    normalized = name.replace("\\", "/")
    parts = PurePosixPath(normalized).parts
    return normalized.startswith("/") or ".." in parts or (len(normalized) > 2 and normalized[1:3] == ":/")


def plist_metadata(data: bytes) -> dict[str, object]:
    try:
        value = plistlib.loads(data)
    except Exception:
        return {}
    keys = ("CFBundleIdentifier", "CFBundleName", "CFBundleShortVersionString", "CFBundleVersion", "MinimumOSVersion", "LSMinimumSystemVersion")
    return {key: value[key] for key in keys if key in value}


def inspect_directory(path: Path) -> dict[str, object]:
    count = total = symlinks = 0
    for item in path.rglob("*"):
        if item.is_symlink():
            symlinks += 1
        elif item.is_file():
            count += 1
            total += item.stat().st_size
    return {"kind": "directory", "file_count": count, "bytes": total, "symlink_count": symlinks}


def inspect_zip(path: Path) -> dict[str, object]:
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        compressed = sum(item.compress_size for item in infos)
        uncompressed = sum(item.file_size for item in infos)
        plists = []
        for item in infos:
            if item.filename.endswith("Info.plist") and item.file_size <= 2_000_000 and len(plists) < 10:
                summary = plist_metadata(archive.read(item))
                if summary:
                    plists.append({"path": item.filename, "metadata": summary})
        return {
            "kind": "zip", "entry_count": len(infos), "compressed_bytes": compressed,
            "uncompressed_bytes": uncompressed,
            "compression_ratio": round(uncompressed / max(compressed, 1), 2),
            "top_level_entries": sorted({n.replace("\\", "/").split("/", 1)[0] for n in names if n}),
            "unsafe_paths": [n for n in names if unsafe_name(n)],
            "duplicate_entries": sorted(n for n, count in Counter(names).items() if count > 1),
            "symlink_entries": [i.filename for i in infos if ((i.external_attr >> 16) & 0o170000) == 0o120000],
            "embedded_plists": plists,
        }


def inspect_tar(path: Path) -> dict[str, object]:
    with tarfile.open(path, mode="r:*") as archive:
        members = archive.getmembers()
        names = [m.name for m in members]
        return {
            "kind": "tar", "entry_count": len(members),
            "uncompressed_bytes": sum(m.size for m in members if m.isfile()),
            "top_level_entries": sorted({n.replace("\\", "/").split("/", 1)[0] for n in names if n}),
            "unsafe_paths": [n for n in names if unsafe_name(n)],
            "duplicate_entries": sorted(n for n, count in Counter(names).items() if count > 1),
            "link_entries": [m.name for m in members if m.issym() or m.islnk()],
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate")
    parser.add_argument("--hash", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    path = Path(args.candidate).expanduser().resolve()
    if not path.exists():
        parser.error(f"candidate does not exist: {path}")
    if path.is_dir():
        metadata = inspect_directory(path)
    elif zipfile.is_zipfile(path):
        metadata = inspect_zip(path)
    elif tarfile.is_tarfile(path):
        metadata = inspect_tar(path)
    else:
        metadata = {"kind": "file", "bytes": path.stat().st_size}
    result = {
        "candidate": str(path), "observed_utc": datetime.now(tz=timezone.utc).isoformat(),
        "modified_utc": iso_time(path.stat().st_mtime), "mode": stat.filemode(path.stat().st_mode),
        **metadata, "sha256": sha256_file(path) if args.hash and path.is_file() else None,
        "limitations": ["Manifest inspection does not prove build, runtime, privacy, security, licensing, human approval, or delivery authority."],
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Candidate: {path}\nKind: {result['kind']}\nModified UTC: {result['modified_utc']}")
        if result.get("sha256"):
            print(f"SHA-256: {result['sha256']}")
        if result.get("unsafe_paths"):
            print(f"WARNING: unsafe archive paths: {len(result['unsafe_paths'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
