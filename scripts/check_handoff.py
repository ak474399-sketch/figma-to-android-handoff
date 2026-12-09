#!/usr/bin/env python3
"""Read-only content and SHA-256 checks for a handoff ZIP."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import sys
from zipfile import BadZipFile, ZipFile

REQUIRED = {"handoff", "specification", "source", "asset_map", "apk", "verification"}


def safe_path(name):
    path = PurePosixPath(name)
    if (not name or path.is_absolute() or path.as_posix() != name
            or "\\" in name or ":" in name or ".." in path.parts):
        raise ValueError(f"Unsafe archive path: {name!r}")
    return name


def verify(archive):
    with ZipFile(archive) as package:
        members = {}
        for info in package.infolist():
            name = safe_path(info.filename.rstrip("/"))
            if name in members or stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError(f"Duplicate or symbolic-link entry: {name}")
            members[name] = info
        manifest_info = members.get("HANDOFF_MANIFEST.json")
        if manifest_info is None or manifest_info.file_size > 1024 * 1024:
            raise ValueError("Expected a root HANDOFF_MANIFEST.json of at most 1 MiB")
        manifest = json.loads(package.read(manifest_info))
        files = manifest["files"]
        if not isinstance(files, list):
            raise ValueError("Manifest files must be a list")

        covered = set()
        roles = set()
        for item in files:
            name = safe_path(item["path"])
            if name == manifest_info.filename or name in covered or name not in members:
                raise ValueError(f"Invalid manifest entry: {name}")
            info = members[name]
            if info.is_dir():
                raise ValueError(f"Expected a file: {name}")
            with package.open(info) as stream:
                checksum = hashlib.sha256()
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    checksum.update(chunk)
            if checksum.hexdigest() != item["sha256"]:
                raise ValueError(f"SHA-256 mismatch: {name}")
            covered.add(name)
            roles.add(item["role"])

        if missing := REQUIRED - roles:
            raise ValueError(f"Missing manifest roles: {', '.join(sorted(missing))}")
        if "original_design" not in roles and not str(manifest.get("original_design_access") or "").strip():
            raise ValueError("Provide the original design or document the access gap")
        unlisted = {name for name, info in members.items()
                    if not info.is_dir() and name != manifest_info.filename} - covered
        if unlisted:
            raise ValueError(f"Unlisted files: {', '.join(sorted(unlisted))}")
        return len(covered)


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} HANDOFF.zip", file=sys.stderr)
        return 2
    try:
        count = verify(sys.argv[1])
    except (BadZipFile, OSError, KeyError, TypeError, ValueError, RuntimeError) as error:
        print(f"Handoff check failed: {error}", file=sys.stderr)
        return 1
    print(f"Verified {count} archived files and required manifest roles.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
