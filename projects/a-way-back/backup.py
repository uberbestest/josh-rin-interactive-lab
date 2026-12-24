"""A Way Back: copy, verify and restore one explicitly selected local folder.

Python 3.11+, standard library only. No uploads, model calls or automatic discovery.
Stop editing the selected folder while copying. This is not an adversarial filesystem
sandbox, encrypted storage, a cloud account export, or a model-state backup.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
from datetime import datetime, timezone

FORMAT = "a-way-back/1"
MAX_ENTRIES = 10000
MAX_FILE_BYTES = 100 * 1024 * 1024
MAX_TOTAL_BYTES = 1024 * 1024 * 1024
MAX_MANIFEST_BYTES = 8 * 1024 * 1024
CHUNK = 1024 * 1024
RESERVED = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
RESERVED.update(prefix + digit for prefix in ("COM", "LPT") for digit in "123456789¹²³")


class BackupError(Exception):
    """The requested operation could not be verified."""


def _component(name):
    if (not name or name in {".", ".."} or name[-1] in " ."
            or any(ord(c) < 32 or 0xD800 <= ord(c) <= 0xDFFF or c in '<>:"/\\|?*' for c in name)
            or name.split(".", 1)[0].upper() in RESERVED
            or len(name.encode("utf-16-le")) > 510):
        raise BackupError("A path contains a name unsafe for portable Windows backups.")


def _relative(value):
    if not isinstance(value, str) or not value:
        raise BackupError("Manifest paths must be nonempty relative strings.")
    for part in value.split("/"):
        _component(part)
    return value


def _absolute(value):
    if isinstance(value, str) and not value.strip():
        raise BackupError("Choose an explicit local folder path.")
    raw = Path(value).expanduser()
    if ".." in raw.parts:
        raise BackupError("Use a path without parent-directory traversal.")
    path = Path(os.path.abspath(raw))
    if path.drive.startswith("\\\\"):
        raise BackupError("Select a local drive rather than a network share.")
    for part in path.parts[1:]:
        _component(part)
    return path


def _safe_stat(path):
    """Inspect every existing component without resolving a link."""
    result = None
    for node in (*reversed(path.parents), path):
        result = node.lstat()
        if stat.S_ISLNK(result.st_mode) or getattr(result, "st_file_attributes", 0) & 0x400:
            raise BackupError("Symlinks, junctions and other reparse points are not supported.")
        if node != path and not stat.S_ISDIR(result.st_mode):
            raise BackupError("A parent path is not a directory.")
    return result


def _directory(value):
    path = _absolute(value)
    if not stat.S_ISDIR(_safe_stat(path).st_mode):
        raise BackupError("Select an existing local directory.")
    if path.drive.startswith("\\\\"):
        raise BackupError("Select a local drive rather than a network share.")
    return path


def _new_directory(value):
    path = _absolute(value)
    _directory(path.parent)
    if path.drive.startswith("\\\\"):
        raise BackupError("Select a local drive rather than a network share.")
    try:
        path.lstat()
    except FileNotFoundError:
        return path
    raise BackupError("The destination already exists. Choose a new folder name.")


def _overlap(left, right):
    a, b = tuple(p.casefold() for p in left.parts), tuple(p.casefold() for p in right.parts)
    if a[:len(b)] == b or b[:len(a)] == a:
        raise BackupError("Source and destination must be separate, non-overlapping folders.")


def _signature(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)


def _cross_signature(info):
    # Windows lstat and fstat can give st_ctime different meanings:
    # https://github.com/python/cpython/issues/157671
    # Compare full signatures only within the same API. Across APIs compare
    # identity, file type, size, mtime, and birthtime where available.
    return (info.st_dev, info.st_ino, stat.S_IFMT(info.st_mode), info.st_size,
            info.st_mtime_ns, getattr(info, "st_birthtime_ns", None))


def _scan(root):
    directories = {"": _signature(_safe_stat(root))}
    files, seen, total = {}, set(), 0
    pending = [root]
    while pending:
        current = pending.pop()
        with os.scandir(current) as entries:
            children = sorted(entries, key=lambda e: e.name.casefold())
        for entry in children:
            path = current / entry.name
            rel = _relative(path.relative_to(root).as_posix())
            folded = rel.casefold()
            if folded in seen:
                raise BackupError("Paths collide when compared without case.")
            seen.add(folded)
            if len(seen) > MAX_ENTRIES:
                raise BackupError("Folder exceeds the 10,000-entry limit.")
            info = _safe_stat(path)
            if stat.S_ISDIR(info.st_mode):
                directories[rel] = _signature(info)
                pending.append(path)
            elif stat.S_ISREG(info.st_mode):
                if info.st_size > MAX_FILE_BYTES:
                    raise BackupError("A file exceeds the 100 MiB limit.")
                total += info.st_size
                if total > MAX_TOTAL_BYTES:
                    raise BackupError("Folder exceeds the 1 GiB total limit.")
                files[rel] = _signature(info)
            else:
                raise BackupError("Only ordinary files and directories are supported.")
    return directories, files


def _read_file(path, output=None, expected=None):
    info = _safe_stat(path)
    if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_FILE_BYTES:
        raise BackupError("Expected an ordinary file within the size limit.")
    before = _signature(info)
    if expected is not None and before != expected:
        raise BackupError("A source file changed before it could be copied.")
    digest, length = hashlib.sha256(), 0
    with path.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        if _cross_signature(opened) != _cross_signature(info):
            raise BackupError("A source file changed while being opened.")
        while chunk := stream.read(CHUNK):
            length += len(chunk)
            if length > MAX_FILE_BYTES:
                raise BackupError("A file grew beyond the size limit.")
            digest.update(chunk)
            if output is not None:
                output.write(chunk)
        if _signature(os.fstat(stream.fileno())) != _signature(opened):
            raise BackupError("A source file changed while being read.")
    if _signature(_safe_stat(path)) != before or length != info.st_size:
        raise BackupError("A source file changed while being read.")
    return length, digest.hexdigest()


def _copy_file(source, destination, expected=None):
    _safe_stat(destination.parent)
    with destination.open("xb") as output:
        result = _read_file(source, output, expected)
        output.flush()
        os.fsync(output.fileno())
    return result


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise BackupError("Manifest has a duplicate JSON field.")
        result[key] = value
    return result


def _bad_number(value):
    raise BackupError("Manifest contains a non-finite number.")


def _load_manifest(snapshot):
    manifest_path = snapshot / "manifest.json"
    info = _safe_stat(manifest_path)
    if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_MANIFEST_BYTES:
        raise BackupError("Manifest is not an ordinary file within the size limit.")
    with manifest_path.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        if _cross_signature(opened) != _cross_signature(info):
            raise BackupError("Manifest changed while being opened.")
        raw = stream.read(MAX_MANIFEST_BYTES + 1)
        if _signature(os.fstat(stream.fileno())) != _signature(opened):
            raise BackupError("Manifest changed while being read.")
    if len(raw) != info.st_size or _signature(_safe_stat(manifest_path)) != _signature(info):
        raise BackupError("Manifest changed while being read.")
    try:
        manifest = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique, parse_constant=_bad_number)
    except (UnicodeError, ValueError, RecursionError) as error:
        raise BackupError("Manifest is not valid UTF-8 JSON.") from error
    if (not isinstance(manifest, dict)
            or set(manifest) != {"format", "created_utc", "directories", "files"}
            or manifest["format"] != FORMAT):
        raise BackupError("Unrecognized manifest format or fields.")
    try:
        datetime.strptime(manifest["created_utc"], "%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        raise BackupError("Manifest needs a valid UTC creation date.") from None
    directories, files = manifest["directories"], manifest["files"]
    if not isinstance(directories, list) or not isinstance(files, list):
        raise BackupError("Manifest entries must be lists.")
    if len(directories) + len(files) > MAX_ENTRIES:
        raise BackupError("Manifest exceeds the entry limit.")
    seen, directory_names, total = set(), set(), 0
    for name in directories:
        _relative(name)
        if name.casefold() in seen:
            raise BackupError("Manifest has duplicate or case-colliding paths.")
        seen.add(name.casefold())
        directory_names.add(name)
    for record in files:
        if not isinstance(record, dict) or set(record) != {"path", "bytes", "sha256"}:
            raise BackupError("Invalid file entry fields.")
        name = _relative(record["path"])
        if name.casefold() in seen:
            raise BackupError("Manifest has duplicate or case-colliding paths.")
        seen.add(name.casefold())
        if type(record["bytes"]) is not int or not 0 <= record["bytes"] <= MAX_FILE_BYTES:
            raise BackupError("Invalid file size.")
        if not isinstance(record["sha256"], str) or not re.fullmatch("[0-9a-f]{64}", record["sha256"]):
            raise BackupError("Invalid SHA-256 value.")
        total += record["bytes"]
    if total > MAX_TOTAL_BYTES:
        raise BackupError("Manifest exceeds the total size limit.")
    for name in list(directory_names) + [r["path"] for r in files]:
        pieces = name.split("/")
        for end in range(1, len(pieces)):
            if "/".join(pieces[:end]) not in directory_names:
                raise BackupError("Manifest does not list every parent directory.")
    return manifest


def _verify_data(root, manifest):
    before = _scan(root)
    directories, files = before
    if set(directories) - {""} != set(manifest["directories"]):
        raise BackupError("Directory inventory differs from the manifest.")
    expected = {r["path"]: r for r in manifest["files"]}
    if set(files) != set(expected):
        raise BackupError("File inventory differs from the manifest.")
    for name in sorted(files):
        length, digest = _read_file(root / name, expected=files[name])
        if length != expected[name]["bytes"] or digest != expected[name]["sha256"]:
            raise BackupError("File bytes differ from the manifest: " + name)
    if _scan(root) != before:
        raise BackupError("Folder changed during verification.")


def verify(snapshot):
    snapshot = _directory(snapshot)
    children = list(snapshot.iterdir())
    for child in children:
        _safe_stat(child)
    if {p.name for p in children} != {"manifest.json", "data"}:
        raise BackupError("Snapshot must contain only manifest.json and data.")
    data = _directory(snapshot / "data")
    manifest = _load_manifest(snapshot)
    _verify_data(data, manifest)
    return manifest


def _make_directories(root, names):
    for name in sorted(names, key=lambda n: (n.count("/"), n)):
        (root / name).mkdir()


def create(source, destination):
    source, destination = _directory(source), _new_directory(destination)
    _overlap(source, destination)
    before = _scan(source)
    directories, files = before
    destination.mkdir(mode=0o700)
    data = destination / "data"
    data.mkdir()
    names = sorted(set(directories) - {""})
    _make_directories(data, names)
    records = []
    for name in sorted(files):
        length, digest = _copy_file(source / name, data / name, files[name])
        records.append({"path": name, "bytes": length, "sha256": digest})
    if _scan(source) != before:
        raise BackupError("Source changed during copying; this snapshot is incomplete.")
    manifest = {
        "format": FORMAT,
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "directories": names,
        "files": records,
    }
    # Check source bytes again: metadata alone can miss an edit, for example
    # on a filesystem with coarse timestamps. This is still not a live-files
    # or adversarial filesystem snapshot; sources must remain closed/stable.
    _verify_data(source, manifest)
    with (destination / "manifest.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(manifest, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    return verify(destination)


def restore(snapshot, destination):
    snapshot, destination = _directory(snapshot), _new_directory(destination)
    _overlap(snapshot, destination)
    manifest = verify(snapshot)
    destination.mkdir(mode=0o700)
    _make_directories(destination, manifest["directories"])
    for record in manifest["files"]:
        length, digest = _copy_file(snapshot / "data" / record["path"], destination / record["path"])
        if length != record["bytes"] or digest != record["sha256"]:
            raise BackupError("Snapshot changed during restoration; destination is incomplete.")
    _verify_data(destination, manifest)
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("create", "verify", "restore"):
        sub = commands.add_parser(command)
        sub.add_argument("source", help="Selected source folder or snapshot folder")
        if command != "verify":
            sub.add_argument("destination", help="New folder; its parent must already exist")
    args = parser.parse_args(argv)
    try:
        if args.command == "verify":
            manifest = verify(args.source)
        elif args.command == "create":
            manifest = create(args.source, args.destination)
        else:
            manifest = restore(args.source, args.destination)
    except (BackupError, OSError, KeyboardInterrupt) as error:
        print("FAILED: " + (str(error) or "Interrupted."), file=sys.stderr)
        print("No successful recovery is reported. A newly created destination may be incomplete. "
              "Keep the originals; choose a new destination for any retry.", file=sys.stderr)
        return 1
    print(f"VERIFIED {args.command}: {len(manifest['files'])} files, "
          f"{sum(r['bytes'] for r in manifest['files'])} bytes. "
          "This checks saved bytes, not their truth, completeness or model identity.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
